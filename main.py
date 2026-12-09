#!/usr/bin/env python3
"""Writes one original one-liner about laziness to /output/entry.txt."""

LINE = (
    "My boss said treat every task like it's urgent, so I treated my nap like "
    "it was urgent too \u2014 I dropped everything, sprinted to the sofa, and now "
    "I'm the only employee who meets deadlines in his sleep."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
