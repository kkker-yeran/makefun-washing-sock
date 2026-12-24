#!/usr/bin/env python3
"""Entry for the make.fun one-line washing machine excuse bounty."""

import argparse
import os

TEXT = (
    "I ate your left striped gym sock because every Friday you overload me, "
    "kick my door shut, then demand an extra spin; I charge overtime "
    "by the sock."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the entry line to a file.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII only."
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line."
    assert len(TEXT) <= 160, f"Entry is {len(TEXT)} characters; limit is 160."

    directory = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(directory, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")

    print(TEXT)


if __name__ == "__main__":
    main()
