#!/usr/bin/env python3
"""Deterministic entry for make.fun: The Funniest One-Line Excuse for Being Late.

Writes the one-line excuse to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR``
(default ``/output``) and prints the same line to stdout.
"""

import os

ENTRY = (
    "Sorry I'm late — my neighbor's goat Kevin got into my kitchen, ate my left shoe, "
    "wore the right one here, and security just issued him a visitor badge."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
