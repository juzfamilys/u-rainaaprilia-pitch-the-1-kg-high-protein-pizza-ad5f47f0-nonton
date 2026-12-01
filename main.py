#!/usr/bin/env python3
"""A tiny tool that publishes one pitch line for a giant pizza.

The program holds a single sentence that sells a one-kilogram,
high-protein pizza. Running it writes that sentence to ``entry.txt``
inside the output directory (``$MAKEFUN_OUTPUT_DIR`` or ``/output``).
Passing ``--check`` only validates the sentence and writes nothing.
"""

import argparse
import os
import sys
from pathlib import Path

PITCH = (
    "One kilogram of pizza, forty grams of protein, zero regrets, "
    "and a crust so strong it could spot you at the gym."
)

MAX_CHARS = 200


def collect_issues(line: str) -> list[str]:
    """Return every rule the given line breaks, in plain words."""
    issues: list[str] = []
    if not line.strip():
        issues.append("the line is blank")
    if line != line.strip():
        issues.append("the line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        issues.append("the line spans more than one line")
    if len(line) > MAX_CHARS:
        issues.append(f"the line is {len(line)} characters, over the {MAX_CHARS} limit")
    if "  " in line:
        issues.append("the line contains two spaces in a row")
    if line and not line.endswith("."):
        issues.append("the line does not end with a full stop")
    return issues


def output_dir() -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def save_pitch(directory: Path) -> Path:
    """Write the pitch to entry.txt with no trailing newline; return the path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(PITCH.encode("utf-8"))
    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the 1 kg high-protein pizza pitch to entry.txt."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the pitch line, do not write entry.txt",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    problems = collect_issues(PITCH)
    if problems:
        for problem in problems:
            print(f"invalid pitch: {problem}", file=sys.stderr)
        return 1
    if args.check:
        print(f"pitch OK ({len(PITCH)} chars): {PITCH}")
        return 0
    path = save_pitch(output_dir())
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
