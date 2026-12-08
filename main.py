#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes a single vivid sentence to /output/entry.txt naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Slip one tinned anchovy fillet into the bubbling pot; it melts unseen, "
    "and springy noodles lift from a glossy, deeply meaty broth that tastes "
    "hours-simmered, never fishy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
