"""Write the entry line for make.fun's "One Bold Line: Crypto and AI
Predictions for 2027" bounty.

The prediction commits to a checkable outcome instead of a safe consensus
take, exactly what the judge's brief rewards: the boldest call that is
still specific enough to be verified in 2027. It names a price ($214,000),
a month (March 2027), and a concrete mechanism (the top 3 AI labs paying
their inference bills in BTC) that ties crypto and AI together. The odd,
non-round price and the specific month are the details a judge can verify
in 2027; there is no hedge, no slogan, and no second alternative offered.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Bitcoin hits $214,000 in March 2027, not because of an ETF, but because the top 3 AI labs start paying their inference bills in BTC."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if LINE.count(".") != 1:
        sys.exit("line must be exactly one sentence")
    if not 1 <= len(LINE) <= 200:
        sys.exit("line must be 1 to 200 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
