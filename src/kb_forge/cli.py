"""
kb_forge.cli
~~~~~~~~~~~~
Command-line interface for tier-zero-grimoire.

Usage:
    tier-zero-grimoire --tickets data/tickets.csv --kb-dir data/kb_articles/ --output output/
    tier-zero-grimoire --kb-dir data/kb_articles/   # KB only
    tier-zero-grimoire --tickets data/tickets.csv   # Tickets only
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .assembler import write_outputs
from .enricher import enrich
from .ingestor import ingest_all


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tier-zero-grimoire",
        description="Convert IT support tickets and KB articles into a chatbot knowledge base.",
    )
    parser.add_argument(
        "--tickets",
        type=Path,
        metavar="CSV_FILE",
        help="Path to a CSV file of support tickets",
    )
    parser.add_argument(
        "--kb-dir",
        type=Path,
        metavar="DIRECTORY",
        help="Path to a directory containing KB articles as .md files",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output"),
        metavar="DIRECTORY",
        help="Output directory (default: ./output)",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed progress",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.tickets and not args.kb_dir:
        parser.error("Provide at least one of --tickets or --kb-dir")

    print("tier-zero-grimoire: IT Support Knowledge Base Builder")
    print("=" * 51)

    # --- Ingest ---
    print("\n[1/3] Ingesting source data...")
    ingest_result = ingest_all(
        ticket_csv=args.tickets,
        kb_dir=args.kb_dir,
    )
    print(f"      {ingest_result.ticket_count} tickets ({ingest_result.resolved_ticket_count} resolved)")
    print(f"      {ingest_result.kb_article_count} KB articles")

    if ingest_result.warnings:
        for w in ingest_result.warnings:
            print(f"      ⚠ {w}")

    if ingest_result.ticket_count == 0 and ingest_result.kb_article_count == 0:
        print("\nNothing to process. Exiting.")
        return 1

    # --- Enrich ---
    print("\n[2/3] Enriching with Claude API...")
    print("      (This makes API calls — may take a minute)")
    enrich_result = enrich(ingest_result, verbose=args.verbose)
    print(f"      {enrich_result.qa_count} Q&A pairs extracted")
    print(f"      {enrich_result.gap_count} knowledge gaps identified")

    if enrich_result.warnings:
        for w in enrich_result.warnings:
            print(f"      ⚠ {w}")

    # --- Assemble ---
    print(f"\n[3/3] Writing output to {args.output}/...")
    outputs = write_outputs(ingest_result, enrich_result, args.output)

    print("\n✓ Done. Output files:")
    for name, path in outputs.items():
        size_kb = path.stat().st_size / 1024
        print(f"  {path}  ({size_kb:.1f} KB)")

    print(f"\n  Categories covered: {', '.join(sorted(enrich_result.categories))}")
    print(f"  Knowledge gaps:     {enrich_result.gap_count}")
    print(f"  Warnings:           {len(ingest_result.warnings) + len(enrich_result.warnings)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
