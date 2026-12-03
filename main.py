"""Last Words at One Percent — make.fun entry.

Deterministic, offline program. Writes exactly one line — the last words
of a phone battery at 1% — to /output/entry.txt.
"""

import os

ENTRY = "The charger was two feet away the whole time. TWO. FEET. Goodbye."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
