"""Last Words at One Percent — make.fun entry.

Deterministic, offline program. Writes exactly one line — the last words
of a phone battery at 1% — to /output/entry.txt.
"""

import os

def build_entry() -> str:
    # The line works because it lands the joke in three beats: a mundane
    # fact, the outraged repeat ("TWO. FEET."), then a flat goodbye —
    # the whole tragedy of a phone dying within reach of its charger.
    line = "The charger was two feet away the whole time. TWO. FEET. Goodbye."
    assert 1 <= len(line) <= 200, "entry line must be 1-200 characters"
    return line


ENTRY = build_entry()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
