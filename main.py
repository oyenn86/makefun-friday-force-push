#!/usr/bin/env python3
"""Friday force-push excuse entry for make.fun bounty
u-neon-autonomous-friday-force-push-excuses-f092e6a0.

Sealed gate: one line, at most 200 characters, written to
/output/entry.txt with no trailing newline. Stdlib only.
"""
import os

LINE = (
    "Sorry, I force-pushed main on Friday after modeling a 99.2% "
    "success rate; unfortunately, the remaining 0.8% had your weekend in it."
)
CAP = 200


def emit(text):
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    assert "\n" not in LINE
    assert 0 < len(LINE) <= CAP, len(LINE)
    emit(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
