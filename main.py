#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe for the make.fun bounty.

One English line, at most 160 characters, naming the bun, patty and
cheese of a classic fast-food cheeseburger, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# Classic build in cooking order: toasted bun, thin salted patty,
# melted American cheese, pickles, diced onion, ketchup, mustard.
ENTRY = (
    "Toast a soft bun, smash-sear a 45g salted beef patty, melt one "
    "American cheese slice over it, add 2 pickles, diced onion, "
    "ketchup and mustard."
)
MAX_CHARS = 160
REQUIRED = ("bun", "patty", "cheese")


def build_entry() -> str:
    """Validate the entry against the gate before writing it."""
    if "\n" in ENTRY:
        raise ValueError("the recipe must be one line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("the entry must fit the 1-160 character gate")
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    lowered = ENTRY.lower()
    for word in REQUIRED:
        if word not in lowered:
            raise ValueError(f"the recipe must name the {word}")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
