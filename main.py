"""The Resolution I Already Broke — make.fun entry, v3.

Writes one line to /output/entry.txt. Gate: 1-160 UTF-8 characters.

v2 (cat coworker Greg) fell r3 88/2056 -> r4 193/2390: the break was
only implied by a fantasy promotion, the laugh needed the reader to
infer Greg is the cat, and relatability stopped at cat owners.
v3 changes premise (30 candidates, sliced head-to-head, CANDIDATES.md):
  C1 resolution named, break explicit and escalated (card sent).
  C2 instant laugh: birthday card for the dog, blocked by a poodle.
  C3 punchy: semicolon beat, killer last word "poodle".
  C4 relatable: checking an ex's profile is ordinary life.
  C5 original: no gym/diet/snooze/inbox/cat-coworker cliche.
Second pass: "stalking my ex online" -> "checking my ex's profile"
(clearer, more ordinary, less creepy; copywriter clarity pass), and
"and" -> semicolon so the poodle lands as its own beat.
"""

import os

LINE = (
    "I resolved to stop checking my ex's profile. "
    "Her dog got a birthday card; I got blocked by a poodle."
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
