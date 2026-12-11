#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the single final line to /output/entry.txt.
See candidates.md for the 24-candidate pairwise elimination.
"""

import os

# Final line, improver round I1 (see candidates.md): bracketed fake-choice
# buttons so it reads as the popup itself, camera-on presentation timing,
# the decorative snooze, and the 4-pixel anticlimax as a closing fragment.
LINE = (
    "Restart required in 10:00. [Restart now] [Later = mid-presentation, "
    "camera on, 40 unsaved tabs gone forever] Snooze is decorative\u2014"
    "for one icon, 4 pixels."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
