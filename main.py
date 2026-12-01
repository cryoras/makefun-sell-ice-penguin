"""Write a single line of 1–199 characters encoded as UTF-8, without a trailing
newline, to /output/entry.txt or the path specified by $OUTPUT_PATH.
"""

import os
from pathlib import Path


ENTRY = "Buy this ice boulder for your nest: your pebble-stealing neighbor can’t steal it without making the whole rookery his getaway crew."


def validate_entry(entry):
    if not 1 <= len(entry) <= 199:
        raise SystemExit("Entry must be 1 to 199 characters long.")
    if not entry.strip():
        raise SystemExit("Entry must contain non-whitespace text.")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("Entry must be a single line.")


def main():
    validate_entry(ENTRY)

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as output_file:
        output_file.write(ENTRY)

    print(f"{ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
