#!/usr/bin/env python3
"""One-line excuse contest entry: coat keys moved to unexpected coat."""

import os
import re


def get_output_path():
    """Determine output path from ENTRY_OUT or default."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out is None:
        return "/output/entry.txt"
    if os.path.isdir(entry_out) or not entry_out.endswith(".txt"):
        return os.path.join(entry_out, "entry.txt")
    return entry_out


def validate(line):
    """Validate line length is within 1..160 characters."""
    assert 1 <= len(line) <= 160, f"Line length {len(line)} not in 1..160"


def main():
    line = "I was ready at eight. My keys had moved to the coat I swore I would never wear again."
    validate(line)

    output_path = get_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
