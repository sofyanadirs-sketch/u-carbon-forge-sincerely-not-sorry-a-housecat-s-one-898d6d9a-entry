#!/usr/bin/env python3
"""Write the Housecat's One-Line Apology entry to /output/entry.txt.

Reads the single-sentence apology from entry.txt, validates it is exactly
one non-empty sentence ending with a period (no embedded newlines), then
writes it to /output/entry.txt with mode 644 and prints it.
"""
import os
import stat
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_entry(path):
    """Read entry.txt and return the single sentence, stripped of trailing whitespace."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        sys.exit("ERROR: entry.txt is empty — expected one non-empty sentence.")
    if len(text) < 10:
        sys.exit("ERROR: entry is too short (%d chars) — expected a full sentence." % len(text))
    if "\n" in text:
        sys.exit("ERROR: entry must be a single line — found an embedded newline.")
    if not text.endswith("."):
        sys.exit("ERROR: entry must end with a period — it is a single sentence, not a fragment.")
    if text.count(".") > 1:
        sys.exit("ERROR: entry must be exactly one sentence — found %d periods." % text.count("."))
    return text


def main():
    line = load_entry(os.path.join(HERE, "entry.txt"))

    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(line)


if __name__ == "__main__":
    main()
