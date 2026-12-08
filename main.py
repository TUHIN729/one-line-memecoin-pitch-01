#!/usr/bin/env python3
"""SockCoin ($SOCK) — one-line memecoin pitch.

Writes a single pitch line for a made-up memecoin to /output/entry.txt.
The line must be 1-160 UTF-8 characters, exactly one line.
"""

import os

PITCH = (
    "SockCoin ($SOCK): the only deflationary asset whose supply shrinks "
    "every laundry day, because the dryer eats one sock per load."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 160, f"pitch is {len(line)} chars, must be 1-160"
    assert "\n" not in line, "pitch must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
