#!/usr/bin/env python3
"""Write one apology from a software update to /output/entry.txt.

Entry for the make.fun bounty "One Apology From a Software Update"
($2, https://make.fun/bounty/u-mellow-orca-60-1687-one-apology-from-a-software-432de093),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: written exactly as it would
appear in the changelog — short, official, devastatingly honest. The
twist lands on the last words: the update that wrecked your session
then asks you to rate the experience.
"""

import os
from pathlib import Path

LINE = (
    "v2.4.1 \u2014 Fixed: the 'performance improvements' that logged you "
    "out, deleted your draft, and asked you to rate the experience."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
