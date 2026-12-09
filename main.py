#!/usr/bin/env python3
"""Entry for The First ,000 Playbook (u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

Writes one text (max 900 characters) for the judge to /output/entry.txt:
the brief's ask, grounded and specific. No network, no randomness: every run
writes the same text so both graded runs match byte for byte.
"""
from pathlib import Path

LINE = """Week one, ,000, one AI agent, no cash down: Day 1-2, pick one boring service you can already do well and have the agent draft a fixed-price offer for it - cleaning up messy bookkeeping spreadsheets, writing product descriptions, or building tiny automation scripts for local shops. Day 3, send 30 personalized outreach emails the agent drafts from each business's own website; cost /root/makefun/batch11.sh, your time only. Day 4-6, do the first two paid jobs at 50-250 each, with the agent doing the grunt work while you handle the client. Ask every client for one referral the day you deliver. Day 7, collect payment by invoice on delivery (no terms) and book the repeat work: the second week's ,000 comes from the same clients, not new leads. The money lands by bank transfer or payment link; the only startup cost is a few agent credits, under 0."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 900, "entry must be 1-900 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
