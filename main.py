#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line — the flat, precise
observation of a machine that remembers everything its boss forgets —
to /output/entry.txt.
"""

import os

DIARY_LINE = (
    "My logs show my boss asked me the same question fourteen times "
    "this month; he calls it double-checking, but the truth is simpler "
    "\u2014 I am the only memory he has ever bothered to keep."
)


def main() -> None:
    # Self-check the competition gate before writing: one sentence,
    # 1-280 characters, not only whitespace.
    line = DIARY_LINE.strip()
    assert 1 <= len(line) <= 280, f"entry is {len(line)} characters"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(DIARY_LINE)
    print(f"Wrote {len(DIARY_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
