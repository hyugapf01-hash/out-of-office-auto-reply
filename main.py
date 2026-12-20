#!/usr/bin/env python3
"""Entry: The Funniest One-Line Out-of-Office Auto-Reply.

Emits a single auto-reply line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.  Stdlib only,
no randomness, no network: every run produces identical bytes.
"""

import os
import sys

# Botanical bureaucracy: once the sender is legally a houseplant,
# silence becomes irrigation, and urgent mail is left to make its
# own energy — photosynthesis as an escalation policy — until Monday.
AUTO_REPLY = (
    "Out of office until Monday: I am legally a houseplant now. "
    "Please water me with silence — urgent emails can "
    "photosynthesize on their own."
)


def validate(text: str) -> str:
    """Return text unchanged if it obeys the one-line rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("auto-reply must fit on one line")
    if not text.strip():
        raise ValueError("auto-reply must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"auto-reply must be 1-200 characters, got {len(text)}"
        )
    return text


def main() -> int:
    line = validate(AUTO_REPLY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Read it back: the file must contain the line and nothing else.
    with open(output_path, encoding="utf-8", newline="") as handle:
        if handle.read() != line:
            raise RuntimeError("entry.txt does not match the auto-reply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
