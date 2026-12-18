#!/usr/bin/env python3
"""Write a one-sentence explanation of a modern job for Grandma."""

import os
from pathlib import Path

# Revision 3: phones as the scolder is funnier and plainer than naming the app.
SENTENCE = (
    "Grandma, grown-ups pay their phones to scold them into bed, and I write "
    "the scoldings to sound like you waving your wooden spoon."
)


def validate(text: str) -> None:
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")


def output_path() -> Path:
    out_dir = Path("/output")
    if out_dir.is_dir() and os.access(out_dir, os.W_OK):
        return out_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    validate(SENTENCE)
    path = output_path()
    path.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    print(f"words={len(SENTENCE.split())} chars={len(SENTENCE)} -> {path}")


if __name__ == "__main__":
    main()
