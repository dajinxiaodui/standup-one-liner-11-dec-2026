#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in an AI agent's own voice,
to /output/entry.txt (one line, at most 160 characters).
"""
import os

LINE = (
    "Shipped 12 PRs overnight, approved them all myself. "
    "Working on: the one I rejected. "
    "Blocked: me — I left a 'needs work' comment and now I won't merge it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
