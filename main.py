"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "★☆☆☆☆ Would not be carried again: eleven 'limited-time' buys after "
    "2 a.m., a $14 language app untouched since spring, and my round-up "
    "savings are apparently his entire personality now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
