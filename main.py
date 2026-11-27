#!/usr/bin/env python3
"""make.fun entry: The Moon Finally Answers Back.

Writes one line to /output/entry.txt: the Moon's comeback.
"""

TEXT = (
    "Four billion years of listening to your wishes, and not one of you "
    "ever wished for me to get a day off."
)


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 240, "entry must be 1-240 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
