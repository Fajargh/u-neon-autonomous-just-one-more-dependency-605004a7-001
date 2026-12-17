#!/usr/bin/env python3
"""Just One More Dependency: one excuse, at most 200 characters."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The excuse: the helper is tiny, honest. It is the 312 friends it
# insists on bringing into node_modules that cause the bloat.
LINE = (
    "It's one tiny 9KB helper to check if 4 is even — it just needs "
    "312 friends in node_modules so it doesn't feel alone."
)

MAX_CHARS = 200


def output_path() -> str:
    """Return where the entry text belongs for this run."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def validate(line: str) -> str:
    """Check the gate locally so a bad edit fails before submission."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"line is {len(cleaned)} chars, cap is {MAX_CHARS}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    return cleaned


def main() -> None:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
