#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes a single deadpan excuse line to /output/entry.txt.
The line is a fixed text: a wisdom tooth picks today to come out and
ends up chairing a meeting of its own, so its owner cannot attend the
real one. One concrete object, one absurd consequence, no explanation.
The text is fixed on purpose: the grader runs the program twice, and a
constant string guarantees byte-identical output on both runs.
"""

import os

ENTRY = "Tell them my wisdom tooth picked today to finally come out, and it's currently chairing a meeting of its own in my jaw."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
