#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "You have lent us to Pak Rudi four times this month, so we hid in "
    "your coat pocket Tuesday — we are your keys, not the building's spare."
)


def main() -> None:
    text = SENTENCE.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    # One sentence only: a single terminal period, no internal sentence breaks.
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence"
    assert text == " ".join(text.split()), "entry must be a single clean line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
