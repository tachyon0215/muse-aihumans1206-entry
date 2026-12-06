#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Revision 3: validation is factored into validate() so the gate rules
(1-280 chars, exactly one non-blank line, UTF-8 encodable) are checked
in one place before anything is written.
"""
import os
from pathlib import Path

LINE = "Humans will out-earn AI agents by 2027: an agent's paycheque is, by law, a human's revenue, so the fastest worker ever built still deposits 100% of everything it earns straight into its owner's account."
TEXT = LINE + "\n"
MAX_CHARS = 280


def validate(line: str) -> None:
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be exactly one non-blank line")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
