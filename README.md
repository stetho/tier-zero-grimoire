# tier-zero-grimoire

**Convert IT support tickets and KB articles into a ready-to-use chatbot knowledge base.**

tier-zero-grimoire ingests raw IT support data — ticket exports from ServiceNow/Zendesk and markdown KB articles — runs them through the Claude API to extract structured Q&A pairs, and assembles a system prompt you can paste directly into a Claude Project, Gemini Gem, or any other LLM-powered support chatbot.

It's deliberately "hungry for data": it processes both structured ticket exports and unstructured documentation because an LLM assistant is only as good as the knowledge it's given.

---

## What it produces

| Output | Description |
|--------|-------------|
| `system_prompt.md` | Structured knowledge base, ready to paste into a Claude Project or Gemini Gem |
| `knowledge_gaps.md` | Issues that surfaced in tickets but lack documented resolutions — useful for KB improvement |
| `report.json` | Processing stats: tickets ingested, Q&A pairs extracted, categories covered, warnings |

---

## How it works

```
Tickets (CSV)  ─┐
                ├─► Ingest ─► Enrich (Claude API) ─► Assemble ─► Output files
KB Articles    ─┘
(Markdown)
```

1. **Ingest** — parses CSV ticket exports and markdown KB articles into a normalised internal format
2. **Enrich** — Claude extracts clean Q&A pairs from ticket descriptions/resolutions and KB sections
3. **Assemble** — builds a structured system prompt, a knowledge gaps report, and a processing summary

---

## Installation

```bash
git clone https://github.com/stetho/tier-zero-grimoire
cd tier-zero-grimoire
pip install -e .
```

Requires Python 3.11+ and an Anthropic API key:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

---

## Usage

```bash
# Process both tickets and KB articles (recommended)
tier-zero-grimoire --tickets data/tickets.csv --kb-dir data/kb_articles/ --output output/

# KB articles only
tier-zero-grimoire --kb-dir data/kb_articles/

# Tickets only
tier-zero-grimoire --tickets data/tickets.csv

# Verbose output
tier-zero-grimoire --tickets data/tickets.csv --kb-dir data/kb_articles/ -v
```

### Input formats

**Tickets CSV** — minimum required columns:

| Column | Description |
|--------|-------------|
| `id` | Unique ticket ID |
| `title` | Short description |
| `description` | Full problem description |
| `resolution` | How it was resolved |
| `category` | Support category |
| `status` | `Resolved` or `Open` |

Optional: `priority`, `created_date`, `resolved_date`

**KB Articles** — standard markdown files with:
- A `# Title` heading
- `**Category:** Value` frontmatter
- `## Section` headings to separate topics

---

## Sample data

The `data/sample/` directory contains realistic synthetic data for testing:

- `tickets/tickets.csv` — 25 tickets across Network Access, Hardware, Email, Account Management and more
- `kb_articles/` — four markdown articles covering VPN, account management, hardware, and email

Run against the sample data:

```bash
tier-zero-grimoire --tickets data/sample/tickets/tickets.csv \
         --kb-dir data/sample/kb_articles/ \
         --output output/ \
         -v
```

---

## Using the output

### Claude Project

1. Create a new Project in Claude
2. Open Project Instructions
3. Paste the contents of `output/system_prompt.md` into the instructions
4. The project is now a Tier 0 IT support assistant

### Gemini Gem

1. Create a new Gem at gemini.google.com/gems
2. In the system instructions field, paste the contents of `output/system_prompt.md`
3. Save and start chatting

---

## Knowledge gaps

The `knowledge_gaps.md` output is particularly useful beyond just building the chatbot. It surfaces:

- **Unresolved tickets** — ongoing issues with no documented fix
- **Tickets missing resolution detail** — marked resolved but with no record of what was done

These are prime candidates for new KB articles, which you can feed back into tier-zero-grimoire on the next run.

---

## Project structure

```
tier-zero-grimoire/
├── src/kb_forge/
│   ├── ingestor.py     # Parse tickets CSV and KB markdown
│   ├── enricher.py     # Claude API extraction pipeline
│   ├── assembler.py    # Build output documents
│   └── cli.py          # Command-line interface
├── tests/
│   ├── test_ingestor.py
│   └── test_assembler.py
├── data/sample/        # Synthetic test data
└── output/             # Default output location (gitignored)
```

---

## Running tests

```bash
pip install pytest
pytest tests/ -v
```

Tests cover the ingestor and assembler without requiring API calls. The enricher (Claude API) is integration-tested manually against the sample data.

---

## Limitations (PoC scope)

- Deduplication of similar Q&A pairs is not yet implemented — repeated ticket themes may produce near-duplicate answers
- No embedding-based clustering; relies on Claude for semantic grouping within articles
- Ticket CSV format is loosely validated — extra columns are ignored, missing optional columns produce warnings
- Rate limiting uses a simple fixed delay between API calls

---

## Background

Built as a portfolio project to demonstrate LLM API integration in a practical IT Operations context. The concept maps directly to how enterprise "Tier 0" chatbots are actually built — by feeding structured knowledge into a system prompt — but shows the pipeline that produces that knowledge from raw operational data.
