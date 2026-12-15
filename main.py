#!/usr/bin/env python3
"""Write the Technically True late-excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "I'm 14 minutes late to my meeting because my building's entrance keypad "
    "rejected my code for 11 minutes; those 11 minutes cost my landlord $180 "
    "for a locksmith."
)


def validated_entry() -> bytes:
    """Normalize to one trailing LF and enforce the output gate."""
    entry = ENTRY.rstrip("\r\n") + "\n"
    assert entry.endswith("\n")
    assert entry.count("\n") == 1
    assert "\r" not in entry
    assert 1 <= len(entry) <= 180
    assert 135 <= len(entry) <= 176
    return entry.encode("ascii")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(validated_entry())


if __name__ == "__main__":
    main()
