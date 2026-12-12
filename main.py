"""Entry for the make.fun bounty: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the one-line entry to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os
import sys

SEGMENTS = (
    "Tell my charger ",
    "I faked every low-battery warning ",
    "for attention. ",
    "This one is—",
)

EXPECTED_LENGTH = 77


def build_entry():
    entry = "".join(SEGMENTS)
    if len(entry) != EXPECTED_LENGTH:
        raise SystemExit(
            "entry length %d, expected %d" % (len(entry), EXPECTED_LENGTH)
        )
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must not contain a newline")
    if entry != entry.strip():
        raise SystemExit("entry must not have leading or trailing spaces")
    return entry


def main():
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must hold the exact entry line.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != entry + "\n":
            raise SystemExit("read-back mismatch: entry.txt differs from entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
