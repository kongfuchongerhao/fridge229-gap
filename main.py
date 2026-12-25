#!/usr/bin/env python3
"""The 2 AM fridge excuse — one-line entry writer.

This entry leans on a small reversal: the narrator is not sneaking
food at 2 AM, the leftover lasagna is the one who reached out first.
Framing the lasagna as family that must not be left on read turns a
guilty midnight raid into an act of basic social decency, which is
where the joke lands.

The script has exactly one job: write the entry line, byte for byte,
to entry.txt inside the output directory. The output directory
defaults to /output (the grader convention) and can be overridden
with the MAKEFUN_OUTPUT_DIR environment variable so the same file
can be exercised locally without touching the real output path.
"""

import os
import sys
from pathlib import Path

# The entry, verbatim. The em dash, the quoted text message, and the
# apostrophe in "don't" are all load-bearing for the punchline, so
# this string is written exactly as authored and never reformatted.
ENTRY = (
    "I'm not raiding the fridge at 2 AM — the leftover lasagna "
    "texted 'come get me,' and I don't leave family on read."
)

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the directory entry.txt should be written into.

    MAKEFUN_OUTPUT_DIR wins when set (local runs, tests); otherwise
    fall back to the grader's /output convention.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: Path) -> Path:
    """Write the entry line plus a trailing newline to entry.txt."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main() -> int:
    target = write_entry(resolve_output_dir())
    # Echo a short confirmation so logs show what landed where.
    # The authored line is 113 characters; the file adds one newline.
    print(f"wrote {len(ENTRY)} chars (+newline) to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
