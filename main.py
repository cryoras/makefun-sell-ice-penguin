import os
from pathlib import Path


ENTRY = "Buy this ice boulder for your nest: your pebble-stealing neighbor can’t steal it without making the whole rookery his getaway crew."


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit("Entry must be 1 to 199 characters long.")
    if not ENTRY.strip():
        raise SystemExit("Entry must contain non-whitespace text.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("Entry must be a single line.")

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as output_file:
        output_file.write(ENTRY)

    print(f"{ENTRY} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
