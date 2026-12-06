#!/usr/bin/env python3
"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
exactly what the entrant would spend their last $100 on, and why.
"""

import os

LINE = (
    "I'd buy a $40 secondhand suit, a $35 month of bus passes and $25 of "
    "groceries: look employable, get to the job, eat until the first "
    "paycheck lands."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
