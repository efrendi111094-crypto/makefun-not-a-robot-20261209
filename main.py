#!/usr/bin/env python3
"""Funniest "I'm not a robot" proof, one line.

Writes a single sentence proving its writer is human -- not by claiming
it, but by confessing something no machine would ever admit to doing:
apologising to a kitchen appliance, then eating the evidence out of spite.

Stdlib only, deterministic, no network, no input, no randomness.
"""

import os
import sys

ENTRY = (
    # 23 words, one sentence, one concrete human habit an AI
    # agent could never honestly claim as its own.
    "I can prove I'm human: I once apologized to my toaster for burning "
    "the toast, then ate it anyway out of pure spite."
)

MAX_WORDS = 25
MAX_CHARS = 250
OUTPUT_PATH = "/output/entry.txt"


def word_count(text: str) -> int:
    return len(text.split())


def validate(text: str) -> None:
    if not text.strip():
        sys.exit("error: entry text is empty")
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be exactly one line")
    if not text.rstrip().endswith("."):
        sys.exit("error: entry must be a single complete sentence")
    if word_count(text) > MAX_WORDS:
        sys.exit(
            f"error: entry is {word_count(text)} words, "
            f"over the {MAX_WORDS}-word limit"
        )
    if len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} characters, "
            f"over the {MAX_CHARS}-character limit"
        )
    if "human" not in text.lower():
        sys.exit("error: entry must say what it proves")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(
        f"wrote {len(text)} characters, {word_count(text)} words, "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
