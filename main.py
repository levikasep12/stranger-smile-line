#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single original sentence (one sentence, at most 280 characters,
no links, no wallet addresses) to /output/entry.txt, as the bounty asks.
Standard library only, no network, no input files, deterministic: every
run writes the same bytes from any working directory.

The sentence turns on a small, true scene: somewhere, a stranger is
retelling a story about a kind person whose name they never learned.
The reader gets to be that unnamed plot twist.
"""

from pathlib import Path

# The sentence itself: one sentence, written for this entry.
LINE = (
    "Somewhere right now, a stranger is telling a story about a kind "
    "person whose name they never learned, and that kind person is you."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 280 or "\n" in text:
        raise ValueError("line must be one line of 1-280 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
