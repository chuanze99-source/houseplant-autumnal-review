#!/usr/bin/env python3
"""Write the houseplant's performance-review line to entry.txt.

The plant files a flat appraisal: strong on apologies, adequate on
watering, and the owner is on a performance plan for rebranding
yellowing leaves as 'autumnal'.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = (
    "Exceeds expectations in apologies, meets expectations in "
    "watering twice a month, and is on a performance plan after "
    "calling my two yellow leaves 'autumnal'."
)


def main() -> None:
    # The gate accepts one line of 1 to 200 characters, no links.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "http" not in LINE and "@" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
