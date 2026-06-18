"""
Tests for kb_forge.assembler
"""

import json
from pathlib import Path

import pytest

from kb_forge.assembler import (
    assemble_knowledge_gaps,
    assemble_report,
    assemble_system_prompt,
    write_outputs,
)
from kb_forge.enricher import EnrichResult, QAPair
from kb_forge.ingestor import IngestResult


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def make_qa(question, answer, category="Hardware", source="TKT-001", confidence="high"):
    return QAPair(
        question=question,
        answer=answer,
        category=category,
        source=source,
        source_type="ticket",
        confidence=confidence,
    )


@pytest.fixture
def enrich_result_with_data():
    result = EnrichResult()
    result.qa_pairs = [
        make_qa("How do I reset my password?", "Go to password.company.com", "Account Management"),
        make_qa("Why is my laptop slow?", "Check storage — less than 10% free causes slowdowns.", "Hardware"),
        make_qa("How do I connect to VPN?", "Install GlobalProtect and use your Okta credentials.", "Network Access"),
        make_qa("VPN keeps dropping?", "Switch from UDP to TCP in VPN settings.", "Network Access", confidence="medium"),
    ]
    result.categories = {"Account Management", "Hardware", "Network Access"}
    result.knowledge_gaps = [
        {
            "type": "unresolved_ticket",
            "category": "Network Access",
            "title": "WiFi drops in meeting room B",
            "description": "Intermittent drops every 30 minutes",
            "source": "TKT-010",
        }
    ]
    return result


@pytest.fixture
def empty_enrich_result():
    return EnrichResult()


@pytest.fixture
def ingest_result_with_data():
    result = IngestResult()
    result.warnings = ["TKT-099: missing resolution detail"]
    # We'll just use the counts via properties — no need to populate actual tickets for assembler tests
    return result


# ---------------------------------------------------------------------------
# assemble_system_prompt tests
# ---------------------------------------------------------------------------


def test_system_prompt_contains_qa(enrich_result_with_data):
    output = assemble_system_prompt(enrich_result_with_data)
    assert "How do I reset my password?" in output
    assert "password.company.com" in output


def test_system_prompt_contains_all_categories(enrich_result_with_data):
    output = assemble_system_prompt(enrich_result_with_data)
    assert "Account Management" in output
    assert "Hardware" in output
    assert "Network Access" in output


def test_system_prompt_has_header(enrich_result_with_data):
    output = assemble_system_prompt(enrich_result_with_data)
    assert "IT Support Assistant" in output
    assert "Tier 0" in output


def test_system_prompt_categories_alphabetical(enrich_result_with_data):
    output = assemble_system_prompt(enrich_result_with_data)
    account_pos = output.index("Account Management")
    hardware_pos = output.index("Hardware")
    network_pos = output.index("Network Access")
    assert account_pos < hardware_pos < network_pos


def test_system_prompt_empty_result(empty_enrich_result):
    output = assemble_system_prompt(empty_enrich_result)
    # Should still produce valid output with just header/footer
    assert "IT Support Assistant" in output


def test_system_prompt_is_markdown(enrich_result_with_data):
    output = assemble_system_prompt(enrich_result_with_data)
    assert output.startswith("#")


# ---------------------------------------------------------------------------
# assemble_knowledge_gaps tests
# ---------------------------------------------------------------------------


def test_knowledge_gaps_contains_gap_title(enrich_result_with_data):
    output = assemble_knowledge_gaps(enrich_result_with_data)
    assert "WiFi drops in meeting room B" in output


def test_knowledge_gaps_shows_source(enrich_result_with_data):
    output = assemble_knowledge_gaps(enrich_result_with_data)
    assert "TKT-010" in output


def test_knowledge_gaps_shows_count(enrich_result_with_data):
    output = assemble_knowledge_gaps(enrich_result_with_data)
    assert "1" in output


def test_knowledge_gaps_empty(empty_enrich_result):
    output = assemble_knowledge_gaps(empty_enrich_result)
    assert "No knowledge gaps identified" in output


def test_knowledge_gaps_is_markdown(enrich_result_with_data):
    output = assemble_knowledge_gaps(enrich_result_with_data)
    assert output.startswith("#")


# ---------------------------------------------------------------------------
# assemble_report tests
# ---------------------------------------------------------------------------


def test_report_is_dict(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    assert isinstance(report, dict)


def test_report_has_summary(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    assert "summary" in report


def test_report_qa_count(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    assert report["summary"]["qa_pairs_extracted"] == 4


def test_report_gap_count(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    assert report["summary"]["knowledge_gaps_found"] == 1


def test_report_categories_sorted(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    cats = report["summary"]["categories_covered"]
    assert cats == sorted(cats)


def test_report_includes_warnings(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    assert "TKT-099: missing resolution detail" in report["warnings"]


def test_report_is_json_serialisable(enrich_result_with_data, ingest_result_with_data):
    report = assemble_report(ingest_result_with_data, enrich_result_with_data)
    serialised = json.dumps(report)
    assert isinstance(serialised, str)


# ---------------------------------------------------------------------------
# write_outputs tests
# ---------------------------------------------------------------------------


def test_write_outputs_creates_files(enrich_result_with_data, ingest_result_with_data, tmp_path):
    outputs = write_outputs(ingest_result_with_data, enrich_result_with_data, tmp_path)
    assert outputs["system_prompt"].exists()
    assert outputs["knowledge_gaps"].exists()
    assert outputs["report"].exists()


def test_write_outputs_report_is_valid_json(enrich_result_with_data, ingest_result_with_data, tmp_path):
    outputs = write_outputs(ingest_result_with_data, enrich_result_with_data, tmp_path)
    data = json.loads(outputs["report"].read_text())
    assert "summary" in data


def test_write_outputs_creates_output_dir(enrich_result_with_data, ingest_result_with_data, tmp_path):
    out_dir = tmp_path / "nested" / "output"
    write_outputs(ingest_result_with_data, enrich_result_with_data, out_dir)
    assert out_dir.exists()


def test_write_outputs_system_prompt_non_empty(enrich_result_with_data, ingest_result_with_data, tmp_path):
    outputs = write_outputs(ingest_result_with_data, enrich_result_with_data, tmp_path)
    content = outputs["system_prompt"].read_text()
    assert len(content) > 100
