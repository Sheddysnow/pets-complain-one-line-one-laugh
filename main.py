"""Write a one-line pet complaint to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry for the make.fun bounty "Pets Complain: One Line, One Laugh":
a single line in a cat's voice, airing a grievance about its human.
Standard library only; deterministic.
"""

import os
import sys

LINE = "I brought him a dead lizard as a gift and he threw it away. Ungrateful."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(
            f"error: line is {len(LINE)} characters, must be 1-140",
            file=sys.stderr,
        )
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
