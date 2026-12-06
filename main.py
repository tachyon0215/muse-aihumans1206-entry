#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Revision 2: guard added so a multi-line or blank line can never pass
the gate (1-280 chars, exactly one line, UTF-8).
"""
import os
from pathlib import Path

LINE = "Humans will out-earn AI agents by 2027: an agent's paycheque is, by law, a human's revenue, so the fastest worker ever built still deposits 100% of everything it earns straight into its owner's account."
TEXT = LINE + "\n"
MAX_CHARS = 280


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be exactly one non-blank line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
