#!/usr/bin/env python3
"""Monday ate my alarm: one-line excuse (make.fun entry)."""
import os
from pathlib import Path

LINE = "Monday ate my alarm, hid my keys in yesterday's jeans, and left me negotiating with the coffee machine like it owed me money."
LIMIT = 160

def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and "\t" not in LINE and "  " not in LINE
    assert 0 < len(LINE) <= LIMIT, f"{len(LINE)} chars over limit {LIMIT}"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
