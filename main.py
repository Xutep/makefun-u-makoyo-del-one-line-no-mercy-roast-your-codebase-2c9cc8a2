#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single deadpan roast of a messy codebase to /output/entry.txt.
Deterministic, stdlib-only, no network, no randomness: the same line,
byte for byte, on every run.
"""

import os

ROAST = (
    "The TODO from 2019 is now load-bearing: delete it and production "
    "falls over, which is more job security than its author ever had."
)


def main() -> None:
    line = ROAST.strip()
    assert "\n" not in line, "roast must be a single line"
    assert 1 <= len(line) <= 180, "roast must be 1-180 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
