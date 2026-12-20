#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday to entry.txt."""

import os
import stat

ENTRY = "Your mom texted 'don't ruin the surprise,' so I said nothing for 3 days — including, tragically, on the actual day."
MAX_LENGTH = 200


def validate(text):
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    char_count = len(text)
    byte_count = len(text.encode("utf-8"))
    if char_count > MAX_LENGTH:
        raise ValueError(f"entry is {char_count} characters, over {MAX_LENGTH}")
    if byte_count > MAX_LENGTH:
        raise ValueError(f"entry is {byte_count} UTF-8 bytes, over {MAX_LENGTH}")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
