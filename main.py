#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. Deterministic, no network, no randomness.

The line stakes one verifiable event (an autonomous AI agent settling a
real purchase in Bitcoin over Lightning with no human sign-off by December
2027) and honestly hedges it (most agent spending will still run on
stablecoins, not BTC), so the end of 2027 can prove it right or wrong.
"""

import os

ENTRY = (
    "By December 2027, at least one autonomous AI agent will pay for a "
    "real purchase in Bitcoin over Lightning without human sign-off "
    "\u2014 yet most agent spending will still run on stablecoins, not BTC."
)


def main() -> None:
    text = ENTRY
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be whitespace only"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read back and verify what was actually written.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text + "\n", "read-back mismatch"
    assert len(written.rstrip("\n")) == len(text) <= 200


if __name__ == "__main__":
    main()
