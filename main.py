#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single line (max 200 characters) — the funniest excuse for
being late — to /output/entry.txt, as the competition requires.

The line is a fixed, hand-written joke (no randomness, no network):
a mourner too polite to overtake a goldfish's funeral procession.
"""

import os

EXCUSE = (
    "I got stuck behind a funeral procession for a goldfish, "
    "and honestly, it felt rude to overtake grief."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    # Scorer validity: not only white space, and no links in the line.
    assert text.strip(), "entry must not be only white space"
    assert "http" not in text.lower(), "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
