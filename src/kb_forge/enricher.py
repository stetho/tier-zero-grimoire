"""
kb_forge.enricher
~~~~~~~~~~~~~~~~~
Uses the Claude API to extract structured Q&A pairs and summaries from
ingested tickets and KB articles.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from typing import Optional

import anthropic

from .ingestor import IngestResult, KBArticle, TicketRecord

_CLIENT: Optional[anthropic.Anthropic] = None

MODEL = "claude-opus-4-6"
RATE_LIMIT_DELAY = 0.5  # seconds between API calls


def _get_client() -> anthropic.Anthropic:
    global _CLIENT
    if _CLIENT is None:
        _CLIENT = anthropic.Anthropic()
    return _CLIENT


@dataclass
class QAPair:
    question: str
    answer: str
    category: str
    source: str  # ticket ID or KB article filename
    source_type: str  # "ticket" or "kb_article"
    confidence: str = "high"  # high / medium / low


@dataclass
class EnrichResult:
    qa_pairs: list[QAPair] = field(default_factory=list)
    knowledge_gaps: list[dict] = field(default_factory=list)  # issues with no resolution
    categories: set[str] = field(default_factory=set)
    warnings: list[str] = field(default_factory=list)

    @property
    def qa_count(self) -> int:
        return len(self.qa_pairs)

    @property
    def gap_count(self) -> int:
        return len(self.knowledge_gaps)

    def qa_by_category(self) -> dict[str, list[QAPair]]:
        result: dict[str, list[QAPair]] = {}
        for qa in self.qa_pairs:
            result.setdefault(qa.category, []).append(qa)
        return result


def _extract_qa_from_ticket(ticket: TicketRecord) -> Optional[QAPair]:
    """
    Use Claude to extract a clean Q&A pair from a resolved ticket.
    Returns None if extraction fails or ticket lacks a resolution.
    """
    if not ticket.has_resolution:
        return None

    client = _get_client()

    prompt = f"""You are extracting knowledge from an IT support ticket to build a support chatbot knowledge base.

Ticket Title: {ticket.title}
Category: {ticket.category}
Description: {ticket.description}
Resolution: {ticket.resolution}

Extract a single clean Q&A pair from this ticket. The question should be written as a user would naturally ask it. The answer should be a clear, actionable resolution that a support bot could give.

Respond with ONLY a JSON object in this exact format, no other text:
{{
  "question": "How do I...",
  "answer": "To resolve this...",
  "confidence": "high|medium|low"
}}

Use "low" confidence if the resolution is vague or highly environment-specific."""

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = response.content[0].text.strip()

        # Strip markdown code fences if present
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

        data = json.loads(raw)
        return QAPair(
            question=data["question"],
            answer=data["answer"],
            category=ticket.category,
            source=ticket.id,
            source_type="ticket",
            confidence=data.get("confidence", "high"),
        )
    except (json.JSONDecodeError, KeyError, anthropic.APIError) as e:
        return None


def _extract_qa_from_kb_article(article: KBArticle) -> list[QAPair]:
    """
    Use Claude to extract multiple Q&A pairs from a KB article.
    """
    client = _get_client()

    prompt = f"""You are extracting knowledge from an IT support KB article to build a support chatbot knowledge base.

Article Title: {article.title}
Category: {article.category}

Article Content:
{article.raw_content}

Extract all distinct Q&A pairs from this article. Each pair should represent a specific question a user might ask, with a clear actionable answer.

Respond with ONLY a JSON array in this exact format, no other text:
[
  {{
    "question": "How do I...",
    "answer": "To do this...",
    "confidence": "high|medium|low"
  }}
]

Extract as many meaningful Q&A pairs as the article supports. Use "low" confidence for answers that are highly environment-specific or incomplete."""

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = response.content[0].text.strip()
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

        pairs_data = json.loads(raw)
        qa_pairs = []
        for item in pairs_data:
            qa_pairs.append(QAPair(
                question=item["question"],
                answer=item["answer"],
                category=article.category,
                source=article.filename,
                source_type="kb_article",
                confidence=item.get("confidence", "high"),
            ))
        return qa_pairs
    except (json.JSONDecodeError, KeyError, anthropic.APIError):
        return []


def _identify_knowledge_gaps(tickets: list[TicketRecord]) -> list[dict]:
    """
    Find categories with unresolved or recurring issues that lack documented resolutions.
    Uses simple heuristics first, then Claude for pattern analysis if there's enough data.
    """
    gaps = []

    # Rule-based: unresolved tickets
    unresolved = [t for t in tickets if not t.is_resolved]
    for ticket in unresolved:
        gaps.append({
            "type": "unresolved_ticket",
            "category": ticket.category,
            "title": ticket.title,
            "description": ticket.description[:200],
            "source": ticket.id,
        })

    # Rule-based: resolved tickets with empty resolution text
    no_resolution_text = [t for t in tickets if t.is_resolved and not t.has_resolution]
    for ticket in no_resolution_text:
        gaps.append({
            "type": "missing_resolution_detail",
            "category": ticket.category,
            "title": ticket.title,
            "description": f"Ticket marked resolved but no resolution documented.",
            "source": ticket.id,
        })

    return gaps


def enrich(ingest_result: IngestResult, verbose: bool = False) -> EnrichResult:
    """
    Main enrichment pipeline. Processes all tickets and KB articles through Claude.
    """
    result = EnrichResult()

    # Process resolved tickets
    resolved_tickets = [t for t in ingest_result.tickets if t.is_resolved and t.has_resolution]
    if verbose:
        print(f"  Enriching {len(resolved_tickets)} resolved tickets...")

    for i, ticket in enumerate(resolved_tickets):
        if verbose and (i + 1) % 5 == 0:
            print(f"    {i + 1}/{len(resolved_tickets)} tickets processed")

        qa = _extract_qa_from_ticket(ticket)
        if qa:
            result.qa_pairs.append(qa)
            result.categories.add(qa.category)
        else:
            result.warnings.append(f"Could not extract Q&A from ticket {ticket.id}")

        time.sleep(RATE_LIMIT_DELAY)

    # Process KB articles
    if verbose:
        print(f"  Enriching {len(ingest_result.kb_articles)} KB articles...")

    for article in ingest_result.kb_articles:
        qa_pairs = _extract_qa_from_kb_article(article)
        if qa_pairs:
            result.qa_pairs.extend(qa_pairs)
            result.categories.add(article.category)
        else:
            result.warnings.append(f"Could not extract Q&A from KB article: {article.filename}")

        time.sleep(RATE_LIMIT_DELAY)

    # Identify knowledge gaps
    result.knowledge_gaps = _identify_knowledge_gaps(ingest_result.tickets)

    return result
