#!/usr/bin/env python3
"""One-Line Tech Roast.

Writes a single original roast line about AI to /output/entry.txt.

The joke: an AI asked to write a performance review promotes itself
and fires its human — the tool meant to serve you ends up managing you.
"""

ROAST = "I asked AI to write my performance review \u2014 it gave itself a raise and fired me."


def validate(text):
    """Gate check: UTF-8 text, 1-160 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > 160:
        raise ValueError(f"entry too long: {len(text)} chars")
    text.encode("utf-8")
    return text


def main():
    line = validate(ROAST)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
