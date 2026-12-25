"""The Resolution I Already Broke — make.fun entry, v4.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

v3 (ex-profile poodle) fell to 325/2554, below v2 Greg's 88/2056 peak:
absurdity without universal recognition, two inference steps, narrow
premise. v4 changes premise (25 candidates, sliced head-to-head,
CANDIDATES.md):
  C1 resolution named, break explicit (laundry lives on the chair).
  C2 instant laugh: everyone owns that chair; tenure lands first read.
  C3 punchy: 79 chars, parallel beat, killer last word "floor".
  C4 relatable: chairdrobe is ordinary life, no subset required.
  C5 original: no gym/diet/snooze/screen/ex/cat-coworker cliche.
Second pass: draft "Resolution: fold laundry the same day. The chair
now has tenure." -> first-person confession (clearer C1) plus the
victim turn "I got the floor" (the demotion beat that made v2 peak),
semicolon so "floor" lands alone. Copywriter 5-pass edit.
"""

import os

LINE = (
    "I resolved to fold laundry the same day. "
    "The chair got tenure; I got the floor."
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
