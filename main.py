"""The Houseplant's Long Memory — entry program (acct 1).

Writes a single line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.

Standard library only. No network, no secrets, no input files.
"""

import os

ENTRY = (
    "You repotted me one Sunday and promised, hand on heart, never again "
    "\u2014 lovely new pot, by the way. The soil's been dry since Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
