#!/usr/bin/env python3
"""Write the cold brew concentrate recipe entry to /output/entry.txt.

Entry for make.fun competition
u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.
Gate: UTF-8 text of 1 to 180 characters.
"""

import sys
from pathlib import Path

ENTRY = (
    "100g coffee, coarse like raw sugar, +500g cold water (1:5) in jar. "
    "Stir 10s, cover, fridge 18h. Filter with paper, dilute 1:2. "
    "Secret: sift out fine dust first; fines turn bitter."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry length {len(text)} outside 1..180")
    if not text.strip():
        raise SystemExit("entry is only white space")
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    staging = out_dir / "entry.txt.tmp"
    staging.write_text(text, encoding="utf-8")
    staging.replace(target)
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("read-back mismatch")
    print(f"wrote {target} ({len(written)} characters)")


if __name__ == "__main__":
    main()
