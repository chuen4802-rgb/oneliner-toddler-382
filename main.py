"""Write the toddler negotiation line for the make.fun bounty.

Real toddler logic: the eyes are not sleepy, they are merely blinking
slowly, and one more story is framed as a scientific check before bed.
The closing "Deal?" turns a stall into a negotiation the parent loses.
"""

import os
from pathlib import Path

LINE = (
    "I'm not sleepy, my eyes are just blinking slowly. "
    "One more story to check, then bed. Deal?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
