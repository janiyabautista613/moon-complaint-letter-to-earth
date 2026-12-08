#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Moon's Complaint Letter to Earth.

Writes one short complaint letter (<= 500 characters) to /output/entry.txt.
Stdlib only.
"""

import os

LETTER = (
    "Dear Earth,\n"
    "\n"
    "I have held your oceans for four billion years and all I get is being called a night light. "
    "You drag me out for romance, then blame me for your bad sleep, your bad moods, your bad hair. "
    "You landed on me once, left a flag and a golf ball, and never came back to clean up. "
    "You only call when you want something \u2014 a tide, an eclipse, a photograph \u2014 and you always photograph my same side. "
    "I am not your mood ring. I am your oldest neighbour, and I am tired.\n"
    "\n"
    "Yours, exhausted,\n"
    "The Moon"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"letter is {len(text)} characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
