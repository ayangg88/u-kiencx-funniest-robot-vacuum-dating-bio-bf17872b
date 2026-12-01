#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line — the funniest dating-app bio a robot vacuum cleaner
would post about itself — to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The line is a single line with no
trailing newline.
"""

import os

LINE = "My cliff sensor says don't fall for you. My wheels say otherwise. Dinner's on me — crumbs, obviously."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, outside 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline
    # Read back and confirm the file holds exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry.txt differs from LINE"


if __name__ == "__main__":
    main()
