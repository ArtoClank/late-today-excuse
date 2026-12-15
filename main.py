#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt.

The line is a three-beat mistaken-identity scene: the funeral home
mistakes the narrator for the eulogist, seats him with the family,
and the punch withholds the one fact a eulogist would need.

Deterministic, no network, no randomness. An optional first argument
overrides the output path for local testing. The bounty gate accepts
UTF-8 text of 1 to 200 characters; this line is 149.
"""

import os
import sys

LINE = (
    "Sorry I'm late: the funeral home mistook me for the eulogist, "
    "seated me with the family, and I learned everything about "
    "Uncle Ray except how he died."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
