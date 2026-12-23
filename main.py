#!/usr/bin/env python3
"""Write one funny line confessing a New Year's resolution already broken."""

import os

ENTRY = (
    "I resolved to spend less, so on Jan 1 I bought a planner to track my "
    "spending — and a nicer pen, because the planner deserved better."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, over the 160 limit"
    print(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
