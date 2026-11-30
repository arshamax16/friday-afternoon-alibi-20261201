#!/usr/bin/env python3
"""Write the Friday Afternoon Alibi one-liner to /output/entry.txt."""

import os

ENTRY = "I rm -rf'd the shared drive at 4:56pm on a Friday. Good news: the recovery script exists. Bad news: it left at 5pm. See you Monday."


def main():
    # Gate: /output/entry.txt must hold 1 to 160 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
