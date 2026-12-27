#!/usr/bin/env python3
"""The Funniest Out-of-Office Reply for New Year's Day.

Writes a single line (1-200 characters) containing a one-sentence
out-of-office reply for New Year's Day to entry.txt in the output
directory. The output directory defaults to /output and can be
overridden with MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = (
    "Thanks for your email — I am out of office for New Year's Day, "
    "and this auto-reply is currently the most productive thing I "
    "have done all year."
)

MAX_LENGTH = 200


def validate(entry: str) -> str:
    """Return entry unchanged if it is a valid one-line entry."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be blank")
    return entry


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(entry: str = ENTRY, directory: str | None = None) -> str:
    validate(entry)
    directory = directory if directory is not None else output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    return path


def main() -> int:
    path = write_entry()
    print(validate(ENTRY))
    print(f"({len(ENTRY)} characters) written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
