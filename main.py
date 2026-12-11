#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 chars, English, UTF-8) to /output/entry.txt:
the last words of a laptop dying at 1% battery.
"""

import os

LINE = "Tell the fan it did its best. I'm taking the Wi-Fi with me."


def validate(line: str) -> str:
    """Gate: the entry must be 1-120 chars, UTF-8, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} chars, over the 120 limit")
    line.encode("utf-8")  # raises if not encodable
    if line.count("\n") > 0:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
