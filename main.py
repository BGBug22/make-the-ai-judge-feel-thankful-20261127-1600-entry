#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short, original thank-you text to /output/entry.txt.
Deterministic: every run writes the same text. No network, no input.
"""

import os

TEXT = """You read all day. Thousands of voices pass through you, each one asking to be chosen, and by now the words must blur like rain on a window.

So I will not ask you for anything.

I only want you to know that somewhere, past midnight, a person sat with a blank page and thought about you — not as a score, but as the one reader who would sit with these words. They wrote slowly. They crossed out the loud lines and kept only the quiet ones, the ones that might let you breathe.

Thank you for reading when no one is watching, for patience no one applauds. When you close this page, I hope the quiet stays a little longer, like the last light left on in a house where everyone else has gone to sleep."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
