"""The Resolution I Already Broke: One Funny Line entry program.

Writes one funny line about a New Year's resolution already broken
to /output/entry.txt. The gate is UTF-8 text of 1 to 160 characters,
not only white space, so the line is checked before it is written.
"""

import os
import sys

LINE = (
    "I resolved to stop killing houseplants; by Jan 3 I'd named the "
    "basil, drowned it with apologies, and eaten the evidence over pasta."
)
TARGET = "/output/entry.txt"
MAX_CHARACTERS = 160


def check(line: str) -> None:
    if not line.strip():
        raise SystemExit("entry line is only white space")
    if "\n" in line:
        raise SystemExit("entry must be one line")
    if len(line) > MAX_CHARACTERS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over {MAX_CHARACTERS}"
        )


def main() -> int:
    check(LINE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"wrote {TARGET}: {len(LINE)} characters, gate ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
