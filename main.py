#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun bounty entry.

Writes a single sentence proving the writer is a human, not an AI
agent, to ``<output_dir>/entry.txt``. The output directory is taken
from the ``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to
``/output`` (the harness path).

The program is fully deterministic: it always writes and prints the
exact same bytes, so two runs produce byte-identical output.
"""

import os
import sys

# The entry: one sentence, 15 words, 74 characters.
# Only a human kicks a robot vacuum, apologizes to it out loud, and
# then feels guilty about it for a week — an AI agent would never
# waste guilt on a machine it just assaulted.
ENTRY = "I kicked my Roomba, apologized to it out loud, and felt guilty for a week."


def main() -> int:
    # Self-check against the bounty gate: 1-250 characters, not only
    # whitespace, at most 25 words, exactly one sentence.
    # Fail loudly instead of writing an invalid entry.
    if not 1 <= len(ENTRY) <= 250 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-250 character gate")
    if len(ENTRY.split()) > 25:
        raise SystemExit("entry exceeds the 25-word limit")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Also keep an identical local copy next to main.py, so the entry
    # is reviewable in the package itself without running the harness.
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
