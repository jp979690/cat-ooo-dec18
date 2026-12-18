#!/usr/bin/env python3
# Revision: line sharpened, gate limit re-checked, and the cat kept in charge.
"""One line: the out-of-office auto-reply a cat leaves while its owner is on vacation."""
import os

TEXT = 'Out of office: my human is on vacation, so all meetings are cancelled, the sunny spot is booked solid, and urgent matters may be slid under the door with treats. - Management (the cat)'

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
