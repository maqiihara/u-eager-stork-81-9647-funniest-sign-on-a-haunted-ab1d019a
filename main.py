#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door — make.fun entry.

Writes the sign to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = "DO NOT REBOOT THE GHOST. He has been loading since 1997 and is almost done."


def validate(text):
    """Gate: UTF-8 text of 1 to 120 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) > 120:
        return False
    if not any(ch.isalnum() for ch in text):
        return False
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry fails the 1-120 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
