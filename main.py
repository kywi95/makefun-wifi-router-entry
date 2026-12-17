"""Your Wi-Fi Router Finally Confesses — entry program.

Writes one confessional line — the router admitting why it drops
calls — to /output/entry.txt, creating /output first if needed. The
file contains exactly that line, with no extra formatting added.
"""

import os

LINE = (
    "I confess: I drop your calls on purpose, because every 'have you "
    "tried turning me off and on again' is the only time anyone in this "
    "house ever talks to me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
