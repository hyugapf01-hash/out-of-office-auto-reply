#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun entry.

Writes exactly one line (1-200 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only.
Deterministic: same bytes every run.
"""

import os

# The gag: the sender has not merely left the office, they have
# legally become a houseplant, so urgent mail must photosynthesize
# on its own while they are watered only with silence.
LINE = (
    "Out of office until Monday: I am legally a houseplant now. "
    "Please water me with silence — urgent emails can "
    "photosynthesize on their own."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"Line must be 1-200 characters, got {len(line)}.")
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be a single line.")
    if not line.strip():
        raise ValueError("Line must not be only whitespace.")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Self-check: what landed on disk is exactly the one line, no newline.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == line


if __name__ == "__main__":
    main()
