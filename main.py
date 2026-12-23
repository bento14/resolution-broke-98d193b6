"""The Resolution I Already Broke — make.fun entry, v2.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

v1 (inbox zero) ranked 891/1103: it gamed its metric instead of
breaking the resolution, and the gag was abstract. v2 changes the
premise entirely (25 candidates, sliced head-to-head, CANDIDATES.md):
  C1 resolution named and clearly broken, even escalated.
  C2 instant laugh: a named cat, Greg, with a career.
  C3 punchy: 78 chars, killer last words "over me".
  C4 relatable: every cat owner has a coworker with whiskers.
  C5 original: no gym/diet/snooze/inbox cliche.
Second pass: "talking to" -> "treating", semicolon -> period for the
deadpan beat, "has been promoted twice" -> "got promoted over me".
"""

import os

LINE = (
    "I resolved to stop treating my cat like a coworker. "
    "Greg got promoted over me."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
