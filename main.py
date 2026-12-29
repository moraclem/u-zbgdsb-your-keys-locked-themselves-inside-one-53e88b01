#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "You have lent us to Pak Rudi four times this month, so we hid in "
    "your coat pocket Tuesday — we are your keys, not the building's spare."
)


def validate_entry(raw: str) -> str:
    """Return the trimmed entry, or fail loudly if it breaks the brief.

    The brief allows exactly one sentence of 1-200 characters on a single
    clean line, so every way of sneaking in a second sentence (an extra
    period, an exclamation, a question mark) is rejected here before any
    file is written.
    """
    text = raw.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence"
    assert text == " ".join(text.split()), "entry must be a single clean line"
    return text


def main() -> None:
    text = validate_entry(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # newline="" keeps the file byte-for-byte the validated sentence:
    # no platform newline translation, no trailing newline added.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
