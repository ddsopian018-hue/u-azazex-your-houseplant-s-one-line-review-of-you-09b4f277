#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt: one sentence, at most
180 characters, from the houseplant's point of view.

The review: Gerald the monstera rates his owner. The hinge is the gap
between the story the owner tells guests ("my thriving monstera") and the
reality the plant lives (watered once a month, brown tips apologised to
in front of the very guests who can see them). One named plant, one
specific neglect, one social lie -- a single vivid scene, not the generic
"you never water me" gag every other entry will submit.
"""

import os
import sys

# The entry: one sentence, 180 characters at most, exactly one terminal
# period, no other terminators, no newlines.
ENTRY = (
    "You call me your thriving monstera, Gerald, yet you water me once "
    "a month and apologise to my brown tips in front of guests who can "
    "already see them."
)

MAX_CHARS = 180


def problems(entry):
    """Return a list of rule violations for the entry, empty if it is valid."""
    found = []
    if not entry:
        found.append("entry is blank")
    if entry != entry.strip():
        found.append("entry has leading or trailing whitespace")
    if "  " in entry:
        found.append("entry has a double space")
    if len(entry) > MAX_CHARS:
        found.append("entry is %d characters, over the %d limit"
                     % (len(entry), MAX_CHARS))
    if entry.count(".") != 1 or not entry.endswith("."):
        found.append("entry must be exactly one sentence ending in a "
                     "single period")
    if any(mark in entry for mark in ("!", "?", "\n", "\r")):
        found.append("entry must contain no !, ? or newline characters")
    return found


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry = ENTRY.strip()
    for problem in problems(entry):
        print(problem, file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        print("round-trip mismatch in entry.txt", file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
