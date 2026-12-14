#!/usr/bin/env python3
"""Entry for make.fun: What Your Phone Battery Really Thinks of You Wins.

Writes one line, 25 words or fewer, in the voice of a phone battery
down to its last 3% charge, to /output/entry.txt. Deterministic,
stdlib only, no network.

The battery spent the afternoon awake holding the grocery list --
milk, eggs, batteries -- and the owner came home with a
'rain'-scented candle. The irony is left unexplained, the way a
deadpan witness would leave it.
"""

import os

ENTRY = (
    "3% left. I stayed awake all afternoon holding your list: "
    "milk, eggs, batteries. You came home with a 'rain'-scented candle."
)


def validated(text):
    # Gate: UTF-8 text of 1..200 characters, one line, <=25 words.
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1..200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
