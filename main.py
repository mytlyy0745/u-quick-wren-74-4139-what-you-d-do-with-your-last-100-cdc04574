#!/usr/bin/env python3
"""Entry for make.fun u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
(What You'd Do With Your Last $100; Python 3.13, standard library only).

Writes the single line — exactly what the entrant would spend their last
$100 on and why — to /output/entry.txt. The text is embedded here, so
both runs write identical bytes.
"""
import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

TEXT = (
    "Groceries, a bus pass, and phone credit \u2014 rice, beans, "
    "and eggs for a month, because the honest answer is boring, "
    "and boring is what keeps you alive until the next $100."
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
