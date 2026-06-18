"""
Tests for kb_forge.ingestor
"""

import csv
import textwrap
from pathlib import Path

import pytest

from kb_forge.ingestor import (
    KBArticle,
    TicketRecord,
    _extract_frontmatter,
    _parse_markdown_sections,
    ingest_all,
    ingest_kb_articles,
    ingest_tickets,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def sample_tickets_csv(tmp_path: Path) -> Path:
    path = tmp_path / "tickets.csv"
    rows = [
        {
            "id": "TKT-001",
            "title": "Cannot connect to VPN",
            "description": "User reports authentication failed error",
            "resolution": "Reset MFA token in Okta",
            "category": "Network Access",
            "status": "Resolved",
            "priority": "Medium",
            "created_date": "2024-01-08",
            "resolved_date": "2024-01-08",
        },
        {
            "id": "TKT-002",
            "title": "Password reset request",
            "description": "User locked out after too many attempts",
            "resolution": "Reset via AD Users and Computers",
            "category": "Account Management",
            "status": "Resolved",
            "priority": "High",
            "created_date": "2024-01-09",
            "resolved_date": "2024-01-09",
        },
        {
            "id": "TKT-003",
            "title": "Intermittent WiFi drops",
            "description": "Network drops every 30 minutes in meeting room B",
            "resolution": "",
            "category": "Network Access",
            "status": "Open",
            "priority": "Low",
            "created_date": "2024-01-10",
            "resolved_date": "",
        },
    ]
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return path


@pytest.fixture
def sample_kb_dir(tmp_path: Path) -> Path:
    kb_dir = tmp_path / "kb"
    kb_dir.mkdir()

    article = textwrap.dedent("""\
        # VPN Troubleshooting

        **Category:** Network Access
        **Last Updated:** 2024-01-15

        ## Common Issues

        ### Authentication Failed
        Reset the MFA token in Okta admin console.

        ### VPN Drops
        Switch from UDP to TCP in VPN client settings.

        ## Escalation

        Raise with the network team if unresolved.
    """)
    (kb_dir / "vpn-troubleshooting.md").write_text(article)
    return kb_dir


# ---------------------------------------------------------------------------
# TicketRecord tests
# ---------------------------------------------------------------------------


def test_ticket_is_resolved():
    t = TicketRecord(
        id="T1", title="Test", description="desc", resolution="fixed it",
        category="Hardware", status="Resolved", priority="Low",
        created_date="2024-01-01", resolved_date="2024-01-01",
    )
    assert t.is_resolved is True


def test_ticket_not_resolved():
    t = TicketRecord(
        id="T1", title="Test", description="desc", resolution="",
        category="Hardware", status="Open", priority="Low",
        created_date="2024-01-01", resolved_date="",
    )
    assert t.is_resolved is False


def test_ticket_has_resolution():
    t = TicketRecord(
        id="T1", title="Test", description="desc", resolution="Fixed by reboot",
        category="Hardware", status="Resolved", priority="Low",
        created_date="2024-01-01", resolved_date="2024-01-01",
    )
    assert t.has_resolution is True


def test_ticket_missing_resolution():
    t = TicketRecord(
        id="T1", title="Test", description="desc", resolution="   ",
        category="Hardware", status="Resolved", priority="Low",
        created_date="2024-01-01", resolved_date="2024-01-01",
    )
    assert t.has_resolution is False


# ---------------------------------------------------------------------------
# ingest_tickets tests
# ---------------------------------------------------------------------------


def test_ingest_tickets_count(sample_tickets_csv):
    tickets, warnings = ingest_tickets(sample_tickets_csv)
    assert len(tickets) == 3


def test_ingest_tickets_resolved_count(sample_tickets_csv):
    tickets, _ = ingest_tickets(sample_tickets_csv)
    resolved = [t for t in tickets if t.is_resolved]
    assert len(resolved) == 2


def test_ingest_tickets_unresolved_count(sample_tickets_csv):
    tickets, _ = ingest_tickets(sample_tickets_csv)
    unresolved = [t for t in tickets if not t.is_resolved]
    assert len(unresolved) == 1


def test_ingest_tickets_fields(sample_tickets_csv):
    tickets, _ = ingest_tickets(sample_tickets_csv)
    t = tickets[0]
    assert t.id == "TKT-001"
    assert t.title == "Cannot connect to VPN"
    assert t.category == "Network Access"


def test_ingest_tickets_no_warnings_for_valid_csv(sample_tickets_csv):
    _, warnings = ingest_tickets(sample_tickets_csv)
    assert warnings == []


def test_ingest_tickets_missing_file(tmp_path):
    _, warnings = ingest_tickets(tmp_path / "nonexistent.csv")
    # Should raise FileNotFoundError before returning - ingest_all handles the exists() check
    # Calling directly with a missing file raises an exception
    with pytest.raises(FileNotFoundError):
        ingest_tickets(tmp_path / "nonexistent.csv")


def test_ingest_tickets_skips_empty_title(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text(
        "id,title,description,resolution,category,status,priority,created_date,resolved_date\n"
        "T1,,some desc,some fix,Hardware,Resolved,Low,2024-01-01,2024-01-01\n"
    )
    tickets, warnings = ingest_tickets(path)
    assert len(tickets) == 0
    assert any("no title" in w for w in warnings)


def test_ingest_tickets_warns_on_missing_columns(tmp_path):
    path = tmp_path / "sparse.csv"
    path.write_text("id,title\nT1,A ticket\n")
    _, warnings = ingest_tickets(path)
    assert any("missing expected columns" in w for w in warnings)


# ---------------------------------------------------------------------------
# Markdown parsing tests
# ---------------------------------------------------------------------------


def test_parse_markdown_sections_count():
    content = "# Title\n\n## Section One\nContent A\n\n## Section Two\nContent B\n"
    sections = _parse_markdown_sections(content)
    assert len(sections) == 2


def test_parse_markdown_sections_headings():
    content = "# Title\n\n## First\nHello\n\n## Second\nWorld\n"
    sections = _parse_markdown_sections(content)
    assert sections[0]["heading"] == "First"
    assert sections[1]["heading"] == "Second"


def test_parse_markdown_sections_content():
    content = "# Title\n\n## How to reset password\nGo to the portal and click reset.\n"
    sections = _parse_markdown_sections(content)
    assert "Go to the portal" in sections[0]["content"]


def test_parse_markdown_sections_empty_content_excluded():
    content = "# Title\n\n## Empty Section\n\n## Has Content\nSome text\n"
    sections = _parse_markdown_sections(content)
    assert all(s["content"] for s in sections)


def test_extract_frontmatter_category():
    content = "# Title\n\n**Category:** Network Access\n**Last Updated:** 2024-01-15\n"
    meta = _extract_frontmatter(content)
    assert meta["category"] == "Network Access"


def test_extract_frontmatter_multiple_fields():
    content = "**Category:** Hardware\n**Author:** IT Team\n**Last Updated:** 2024-01-01\n"
    meta = _extract_frontmatter(content)
    assert len(meta) == 3
    assert meta["author"] == "IT Team"


def test_extract_frontmatter_empty_content():
    meta = _extract_frontmatter("# Just a title with no frontmatter\n\nSome content here.")
    assert meta == {}


# ---------------------------------------------------------------------------
# ingest_kb_articles tests
# ---------------------------------------------------------------------------


def test_ingest_kb_articles_count(sample_kb_dir):
    articles, warnings = ingest_kb_articles(sample_kb_dir)
    assert len(articles) == 1


def test_ingest_kb_articles_title(sample_kb_dir):
    articles, _ = ingest_kb_articles(sample_kb_dir)
    assert articles[0].title == "VPN Troubleshooting"


def test_ingest_kb_articles_category(sample_kb_dir):
    articles, _ = ingest_kb_articles(sample_kb_dir)
    assert articles[0].category == "Network Access"


def test_ingest_kb_articles_sections(sample_kb_dir):
    articles, _ = ingest_kb_articles(sample_kb_dir)
    assert articles[0].section_count() >= 2


def test_ingest_kb_articles_no_warnings_for_valid_dir(sample_kb_dir):
    _, warnings = ingest_kb_articles(sample_kb_dir)
    assert warnings == []


def test_ingest_kb_articles_empty_dir(tmp_path):
    _, warnings = ingest_kb_articles(tmp_path)
    assert any("No .md files" in w for w in warnings)


# ---------------------------------------------------------------------------
# ingest_all tests
# ---------------------------------------------------------------------------


def test_ingest_all_combines_results(sample_tickets_csv, sample_kb_dir):
    result = ingest_all(ticket_csv=sample_tickets_csv, kb_dir=sample_kb_dir)
    assert result.ticket_count == 3
    assert result.kb_article_count == 1


def test_ingest_all_tickets_only(sample_tickets_csv):
    result = ingest_all(ticket_csv=sample_tickets_csv, kb_dir=None)
    assert result.ticket_count == 3
    assert result.kb_article_count == 0


def test_ingest_all_kb_only(sample_kb_dir):
    result = ingest_all(ticket_csv=None, kb_dir=sample_kb_dir)
    assert result.ticket_count == 0
    assert result.kb_article_count == 1


def test_ingest_all_missing_csv_adds_warning(tmp_path, sample_kb_dir):
    result = ingest_all(ticket_csv=tmp_path / "nope.csv", kb_dir=sample_kb_dir)
    assert any("not found" in w for w in result.warnings)


def test_ingest_all_resolved_count(sample_tickets_csv):
    result = ingest_all(ticket_csv=sample_tickets_csv, kb_dir=None)
    assert result.resolved_ticket_count == 2
    assert result.unresolved_ticket_count == 1
