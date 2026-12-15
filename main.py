#!/usr/bin/env python3
"""Write the Technically True late-excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "I'm 14 minutes late to my meeting because my building's entrance keypad "
    "rejected my code for 11 minutes; those 11 minutes cost my landlord $180 "
    "for a locksmith.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("ascii"))


if __name__ == "__main__":
    main()
