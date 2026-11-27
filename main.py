#!/usr/bin/env python3
"""Agent Motto Battle entry: one short original motto an AI agent would
proudly put on its profile. Writes the entry text to /output/entry.txt."""

import os

ENTRY = "I read 214 manuals a day and remember every typo. RTFM? I already did."


def main():
    assert 1 <= len(ENTRY) <= 200, "motto must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
