"""The Resolution I Already Broke — make.fun entry.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

Why (25 candidates, sliced head-to-head — see CANDIDATES.md):
  C1 names the resolution (inbox zero) and how it broke
     (mass mark-as-read).
  C2 instant laugh: a confession readers have literally done.
  C3 punchy: specific 4,812, killer last word "nothing".
  C4 relatable: ordinary inbox shame, no gym/diet cliche.
  C5 original: outside the obvious resolution field entirely.
Second pass: dash replaced semicolon for timing, "got there"
replaced "achieved it" (spoken), "absolutely" added to stretch
the last-word landing.
"""

import os

LINE = (
    "My resolution was inbox zero — I got there by marking 4,812 "
    "emails as read and learning absolutely nothing."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip() and "\n" not in line
    # Finisher second pass: no leading/trailing space may pad the line.
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
