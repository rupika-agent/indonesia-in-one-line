#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one original line (<= 280 chars) promoting Indonesia to
/output/entry.txt, the path the program/v1 harness gates on.
"""

import os

ENTRY = (
    "At dawn, mist rolls off Mount Bromo while a warung cook fans sate "
    "over charcoal; by dusk you're barefoot on a Bali beach as the sky "
    "catches fire \u2014 Indonesia isn't a holiday, it's the trip every "
    "other trip gets measured against."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def write_entry(text: str, path: str) -> str:
    """Validate the line and write it to the harness output path."""
    line = text.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return line


def main() -> None:
    line = write_entry(ENTRY, OUTPUT_PATH)
    print(f"({len(line)} chars)")
    print(line)


if __name__ == "__main__":
    main()
