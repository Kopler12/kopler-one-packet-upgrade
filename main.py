#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes a single vivid sentence to /output/entry.txt naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Toast the dry noodle block in sizzling butter until golden and nutty, "
    "then simmer it in half the water so the broth turns glossy, rich, and "
    "clinging instead of thin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
