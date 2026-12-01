"""Pitch the 1 kg High-Protein Pizza — a one-liner entry for make.fun.

This program writes the entry line for the competition
"u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0" into entry.txt,
byte-for-byte with no trailing newline — exactly the text the
grader is expected to read back, nothing added, nothing trimmed.

Usage:
    python3 main.py [--check]

With --check it only validates the line and writes nothing.
Otherwise it writes entry.txt into $MAKEFUN_OUTPUT_DIR (default /output).
Only the Python standard library is used.
"""

import os
import sys

ENTRY_LINE = (
    "One kilogram of pizza, forty grams of protein, zero regrets, "
    "and a crust so strong it could spot you at the gym."
)

MAX_LENGTH = 200  # competition cap: one line, at most 200 characters


def validate(line):
    """Check the entry line against the competition's one-liner rules."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_LENGTH:
        problems.append("line is longer than %d characters" % MAX_LENGTH)
    if "  " in line:
        problems.append("line contains a double space")
    if not line.endswith("."):
        problems.append("line must end with a full stop")
    return problems


def main(argv):
    check_only = "--check" in argv
    problems = validate(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("invalid: %s" % problem, file=sys.stderr)
        return 1
    if check_only:
        print("OK: %d chars" % len(ENTRY_LINE))
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY_LINE.encode("utf-8"))
    print("wrote %s (%d chars)" % (path, len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
