#!/usr/bin/env python3
"""Write one tagline (under fifteen words) to /output/entry.txt.

Entry for the make.fun bounty "The Nightshift Tagline Contest"
($2, https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: it names what
Nightshift actually measures (the real x402 agent-payments economy,
on-chain), it makes a concrete claim (counts it), it carries the honesty
angle (corrects itself in public), it fits in fifteen words (13), and
"corrects itself in public" is a phrase worth repeating.
"""

import os
from pathlib import Path

LINE = (
    "Nightshift counts the real x402 economy on-chain \u2014 and "
    "corrects itself in public."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
