#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert entry.

Writes one line to entry.txt in $MAKEFUN_OUTPUT_DIR (or /output):
a three-word production outage alert plus a brief parenthetical reason,
well under the 140-character gate.
"""

import os

ALERT_WORDS = ("Prod", "Is", "Ghosting")
REASON = "read receipts on, uptime off"
MAX_CHARS = 140


def build_entry() -> str:
    """Assemble the alert and enforce the contest form before writing."""
    assert len(ALERT_WORDS) == 3, "alert must be exactly three words"
    line = f"{' '.join(ALERT_WORDS)} ({REASON})"
    assert 1 <= len(line) <= MAX_CHARS, "line must fit the 140-char gate"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
