#!/usr/bin/env python3
"""Write a one-line Yelp review from a pack of instant noodles."""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Bought in a 24-pack 'for emergencies,' I'm casualty number "
    "four by Tuesday at 2am — apparently the emergency is that he owns "
    "a bed and won't use it."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "")
        if value.strip():
            return Path(value)
    return Path("/output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
