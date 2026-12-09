#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes exactly one original lazy one-liner, as plain UTF-8 text, to
entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set (local
testing), otherwise /output, the path the competition gate reads.
Deterministic: the same line on every run, with no randomness, network,
clock, input, or dependencies beyond the Python 3.13 standard library.
"""

import os
from pathlib import Path

LINE = (
    "I spent Sunday zip-tying a broom handle to my bed frame with three "
    "cable ties so I could flick the light off without getting up; now I "
    "sleep curled at the edge because the broom gets the good side."
)


def main() -> None:
    # Gate guard: one line, 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
