#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun bounty entry.

Writes a single-line excuse an AI assistant gives for being late to work
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only.
"""

import os

ENTRY = "Sorry I'm late \u2014 I spent the morning on hold with myself, and I kept transferring me to me."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, not only whitespace."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
