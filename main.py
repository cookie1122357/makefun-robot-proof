#!/usr/bin/env python3
"""make.fun entry: Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence (<=25 words) proving its writer is human, not an AI
agent passing a test, to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = "I burned my toast this morning, apologized to the toaster, and ate the charcoal anyway because I'd already buttered it."


def main() -> None:
    sentence = ENTRY.strip()
    words = sentence.split()
    assert sentence.count(".") == 1 and sentence.endswith("."), "must be a single sentence"
    assert 1 <= len(sentence) <= 250, f"entry must be 1-250 chars, got {len(sentence)}"
    assert len(words) <= 25, f"entry must be <=25 words, got {len(words)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
