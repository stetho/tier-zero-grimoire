"""
kb_forge.ingestor
~~~~~~~~~~~~~~~~~
Ingests raw support data (ticket CSV and KB markdown files) into a
normalised internal format ready for enrichment.
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class TicketRecord:
    id: str
    title: str
    description: str
    resolution: str
    category: str
    status: str
    priority: str
    created_date: str
    resolved_date: str

    @property
    def is_resolved(self) -> bool:
        return self.status.lower() == "resolved"

    @property
    def has_resolution(self) -> bool:
        return bool(self.resolution and self.resolution.strip())


@dataclass
class KBArticle:
    filename: str
    title: str
    category: str
    raw_content: str
    sections: list[dict] = field(default_factory=list)

    def section_count(self) -> int:
        return len(self.sections)


@dataclass
class IngestResult:
    tickets: list[TicketRecord] = field(default_factory=list)
    kb_articles: list[KBArticle] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ticket_count(self) -> int:
        return len(self.tickets)

    @property
    def kb_article_count(self) -> int:
        return len(self.kb_articles)

    @property
    def resolved_ticket_count(self) -> int:
        return sum(1 for t in self.tickets if t.is_resolved)

    @property
    def unresolved_ticket_count(self) -> int:
        return sum(1 for t in self.tickets if not t.is_resolved)


def ingest_tickets(path: Path) -> tuple[list[TicketRecord], list[str]]:
    """
    Parse a CSV file of support tickets.
    Returns (tickets, warnings).
    """
    tickets: list[TicketRecord] = []
    warnings: list[str] = []

    required_columns = {"id", "title", "description", "resolution", "category", "status"}

    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)

        if reader.fieldnames is None:
            warnings.append(f"{path.name}: file appears to be empty")
            return tickets, warnings

        actual_columns = {c.strip().lower() for c in reader.fieldnames}
        missing = required_columns - actual_columns
        if missing:
            warnings.append(
                f"{path.name}: missing expected columns: {', '.join(sorted(missing))}"
            )

        for i, row in enumerate(reader, start=2):  # start=2 accounts for header row
            # Normalise keys to lowercase stripped
            row = {k.strip().lower(): (v or "").strip() for k, v in row.items()}

            ticket_id = row.get("id", f"ROW-{i}")
            if not row.get("title"):
                warnings.append(f"Row {i}: ticket {ticket_id} has no title — skipping")
                continue

            ticket = TicketRecord(
                id=ticket_id,
                title=row.get("title", ""),
                description=row.get("description", ""),
                resolution=row.get("resolution", ""),
                category=row.get("category", "Uncategorised"),
                status=row.get("status", "Unknown"),
                priority=row.get("priority", "Unknown"),
                created_date=row.get("created_date", ""),
                resolved_date=row.get("resolved_date", ""),
            )
            tickets.append(ticket)

    return tickets, warnings


def _parse_markdown_sections(content: str) -> list[dict]:
    """
    Split a markdown document into sections based on ## headings.
    Returns list of dicts with 'heading' and 'content'.
    """
    sections = []
    current_heading = "Introduction"
    current_lines: list[str] = []

    for line in content.splitlines():
        if line.startswith("## "):
            if current_lines:
                sections.append({
                    "heading": current_heading,
                    "content": "\n".join(current_lines).strip(),
                })
                current_lines = []
            current_heading = line.lstrip("# ").strip()
        elif not line.startswith("# "):  # skip the top-level title
            current_lines.append(line)

    if current_lines:
        sections.append({
            "heading": current_heading,
            "content": "\n".join(current_lines).strip(),
        })

    return [s for s in sections if s["content"]]


def _extract_frontmatter(content: str) -> dict[str, str]:
    """
    Extract simple key: value metadata from bold markdown frontmatter lines.
    e.g. **Category:** Network Access  -> {"category": "Network Access"}
    """
    metadata: dict[str, str] = {}
    pattern = re.compile(r"\*\*(.+?):\*\*\s*(.+)")
    for match in pattern.finditer(content):
        key = match.group(1).strip().lower()
        value = match.group(2).strip()
        metadata[key] = value
    return metadata


def ingest_kb_articles(directory: Path) -> tuple[list[KBArticle], list[str]]:
    """
    Parse all markdown files in a directory as KB articles.
    Returns (articles, warnings).
    """
    articles: list[KBArticle] = []
    warnings: list[str] = []

    md_files = sorted(directory.glob("*.md"))
    if not md_files:
        warnings.append(f"No .md files found in {directory}")
        return articles, warnings

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")

        # Extract title from first # heading
        title = md_file.stem.replace("-", " ").title()
        for line in content.splitlines():
            if line.startswith("# "):
                title = line.lstrip("# ").strip()
                break

        metadata = _extract_frontmatter(content)
        category = metadata.get("category", "General")
        sections = _parse_markdown_sections(content)

        if not sections:
            warnings.append(f"{md_file.name}: no sections found — article may be malformed")

        article = KBArticle(
            filename=md_file.name,
            title=title,
            category=category,
            raw_content=content,
            sections=sections,
        )
        articles.append(article)

    return articles, warnings


def ingest_all(ticket_csv: Optional[Path], kb_dir: Optional[Path]) -> IngestResult:
    """
    Top-level ingest function. Accepts optional paths for tickets and KB articles.
    Returns a combined IngestResult.
    """
    result = IngestResult()

    if ticket_csv:
        if not ticket_csv.exists():
            result.warnings.append(f"Ticket CSV not found: {ticket_csv}")
        else:
            tickets, warnings = ingest_tickets(ticket_csv)
            result.tickets.extend(tickets)
            result.warnings.extend(warnings)

    if kb_dir:
        if not kb_dir.exists():
            result.warnings.append(f"KB articles directory not found: {kb_dir}")
        else:
            articles, warnings = ingest_kb_articles(kb_dir)
            result.kb_articles.extend(articles)
            result.warnings.extend(warnings)

    return result
