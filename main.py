#!/usr/bin/env python3
from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

EXCUSE = (
    "Sorry, Marcus, at 7:42 I saw you wave, but after 3,000 mornings "
    "of exact change and no hello, I wanted you to wave at my taillights once."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
