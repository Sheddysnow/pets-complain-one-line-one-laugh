"""Entry for the make.fun bounty "Pets Complain: One Line, One Laugh".

A cat airs a grievance about its human in a single line, written to the
entry file the harness reads.
"""

import os
from pathlib import Path

ENTRY = "I brought him a dead lizard as a gift and he threw it away. Ungrateful."


def run() -> int:
    # The gate counts characters: the entry must be 1-140 characters long.
    if not 1 <= len(ENTRY) <= 140:
        print(f"error: entry is {len(ENTRY)} characters, but the gate allows 1-140")
        return 1
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be exactly one line with no surrounding whitespace")
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


exit(run())
