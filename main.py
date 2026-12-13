#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Print the router's excuse and write it to entry.txt for the judge."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    line = (HERE / "line.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 200 and "\n" not in line, "line must fit the gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
