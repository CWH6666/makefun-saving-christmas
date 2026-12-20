"""Title: Saving Christmas

Drafts considered:
1. Dad began, "If seven kids share one cookie..." I ate it. No fractions
   on Christmas. - inventive, but the excuse needs a beat to decode.
2. You said, "Take the last cookie." I didn't know my line was
   "No, you take it." - sharp social ritual, less Christmas in the line.
3. Mom said no presents till the table was clear. That cookie was
   holding up Christmas. - winner: airtight excuse first, then the
   selfish act reframed as saving the holiday.

Revision note: "until" became "till" on the second pass - one syllable
saved, and it sounds like a kid quoting Mom verbatim.
"""

import os
from pathlib import Path

ENTRY = (
    "Mom said no presents till the table was clear. "
    "That cookie was holding up Christmas."
)
LIMIT = 120


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, excuse first)")


if __name__ == "__main__":
    main()
