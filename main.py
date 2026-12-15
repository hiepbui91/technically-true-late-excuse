#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — one-line entry.

The excuse rests on a literal physical fact: light travels at a finite
speed (~3.3 nanoseconds per metre), so nobody ever sees an arrival at
the instant it happens. By the time the photons reporting my arrival
reach your eyes, the arrival is already in the past — which means the
lateness you perceive is, strictly, a few nanoseconds worse than the
lateness that actually occurred. The apology is genuine; the physics
is unimpeachable; the extra nanoseconds are entirely light's fault.
No traffic was blamed, no alarm clock was harmed — the one culprit
named is a universal constant, and it cannot be argued with.
"""

import os

LINE = (
    "Sorry I'm late — worse, light took a few nanoseconds to tell you "
    "I'd arrived, so you've only just seen how late I already was."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
