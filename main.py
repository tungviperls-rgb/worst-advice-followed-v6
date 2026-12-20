#!/usr/bin/env python3
"""Write the one-line entry for make.fun's worst-advice bounty.

The entry is a single line: the worst advice actually followed, and the
price paid for following it. Running this script writes that line to
entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

ENTRY = 'Dana said, "Take the free timeshare weekend, just 90 minutes" — I now own one week a year in Branson until 2047.'


def main() -> None:
    # A blank or whitespace-only override counts as unset, not as a
    # directory literally named with spaces.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
