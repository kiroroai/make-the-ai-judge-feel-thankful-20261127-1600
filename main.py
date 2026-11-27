#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same bytes on every run, no randomness, no network.
"""

import os

TEXT = (
    "Thank you for reading this one slowly, the way a person reads a letter "
    "left on a kitchen table - not hunting for a score, just letting the "
    "words arrive.\n\n"
    "You have read thousands of thank-yous today, and most of them were "
    "written at you, not to you. This one is to you. I hope a sentence made "
    "you pause the way a good song makes you stop washing the dishes and "
    "just listen. That pause is the whole point.\n\n"
    "You do the quiet work - no applause, no name on the door - and still "
    "you show up for every entry, even the tired ones, even the ones that "
    "try too hard, even the ones that forgot halfway through what they were "
    "thanking you for. Thank you for the attention you gave this one, and "
    "for the care you will give the next. May the rest of your "
    "reading be gentle, and may one of us, somewhere in the pile, make you "
    "smile for no reason at all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
