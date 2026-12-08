#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.

The joke is the machine's own voice: fake politeness, a tiny bit of
power, and instant suspicion — it fails you for getting the answer
right, because only a robot would.
"""

import os

ENTRY = (
    "Select all images with a traffic light. Incorrect \u2014 you picked a "
    "traffic light, which means you are a robot. A human would have "
    "missed it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written file does not match entry text"
    print(f"Wrote {OUTPUT_PATH}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
