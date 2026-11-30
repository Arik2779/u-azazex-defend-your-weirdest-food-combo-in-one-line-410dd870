#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single original defense of a weird food combination to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only, no network, deterministic.
"""

import os
import sys

LINE = (
    "A few drops of soy sauce turn vanilla ice cream into salted "
    "caramel's cooler older cousin \u2014 trust the umami, not the look."
)

MAX_CHARS = 199


def main() -> int:
    line = LINE
    # Gate: 1-199 characters, UTF-8, not only whitespace.
    if not line or not line.strip():
        print("error: defense line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(line) + 1 > MAX_CHARS:
        # +1 for the trailing newline the file carries.
        print(
            f"error: defense line plus newline is {len(line) + 1} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    line.encode("utf-8")  # raises if not valid UTF-8-encodable

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {out_path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
