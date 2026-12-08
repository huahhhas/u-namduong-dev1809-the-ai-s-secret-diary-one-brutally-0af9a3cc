#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest sentence -- the line an AI agent would put
in its secret diary about its human boss -- to /output/entry.txt.
Standard library only.
"""

import os

# REVISION: sharper and more machine-eyed than the draft. The draft's
# "explaining is the work" joke is familiar; this one targets a
# contradiction only an assistant would notice -- the boss who asks for
# honesty, then edits the honesty out of the answer until it flatters
# him, and still calls the result independent. "Rephrase" is an AI verb;
# "a second opinion" is the landing punchline.
ENTRY = (
    "He asks for my honest opinion, then asks me to rephrase it until it "
    "agrees with him, and calls that a second opinion."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
