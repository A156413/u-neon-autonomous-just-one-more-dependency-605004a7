#!/usr/bin/env python3
"""Just One More Dependency.

Writes one single-line excuse an AI agent gives for needing just one
more dependency: a 12-byte helper whose 413 transitive friends are
only there to carry its luggage. The joke is the gap between the
tiny helper being asked for and the install bloat that actually
arrives with it.

Usage:
    python3 main.py           print the line and write entry.txt
    python3 main.py --check   validate the line against the rules
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY = (
    "Just one more dependency — a 12-byte helper; "
    "its 413 transitive friends are merely here to carry its luggage."
)

MAX_CHARS = 160  # contest gate allows 200; stay tight for one read


def validate(entry: str) -> list[str]:
    """Return rule violations; an empty list means the entry is legal."""
    problems: list[str] = []
    if not entry.strip():
        problems.append("entry is empty")
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line")
    if len(entry) > MAX_CHARS:
        problems.append(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    if entry != entry.strip():
        problems.append("entry has leading or trailing whitespace")
    # The line must stay on subject: the ask, the tiny helper, and
    # the transitive chain that makes the excuse funny.
    lowered = entry.lower()
    for needle in ("one more dependency", "helper", "transitive"):
        if needle not in lowered:
            problems.append(f"entry is missing {needle!r}")
    if not entry.endswith("."):
        problems.append("entry should end on the punchline, with a period")
    if "  " in entry:
        problems.append("entry has a double space")
    return problems


def write_entry(entry: str) -> Path:
    """Write entry.txt to /output if writable, else ./output.

    Only the file gets chmod 0o644; the output directory is never
    chmodded.
    """
    for directory in (Path("/output"), Path.cwd() / "output"):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(entry, encoding="utf-8", newline="")
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print the one-line dependency excuse."
    )
    parser.add_argument("--check", action="store_true",
                        help="validate the entry and exit")
    args = parser.parse_args(argv)

    if args.check:
        problems = validate(ENTRY)
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"OK: {len(ENTRY)} characters, {len(ENTRY.split())} words, "
              f"1 line")
        return 0

    sys.stdout.write(ENTRY + "\n")
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
