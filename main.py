#!/usr/bin/env python3
"""Monday Ate My Alarm — make.fun entry.

Pure Python standard library, no network. Writes one line
(160 characters or fewer) deterministically to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
from pathlib import Path

LINE = (
    "Monday ate my alarm, hid my keys in yesterday's jeans, and "
    "left me negotiating with the coffee machine like it owed me money."
)
LIMIT = 160


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")


def write_entry(line: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    validate(LINE)
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
