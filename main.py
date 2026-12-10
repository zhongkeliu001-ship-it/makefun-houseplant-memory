"""The Houseplant's Long Memory — entry program (acct 1).

Writes a single line, the note a neglected houseplant leaves for the
person who forgot to water it, to /output/entry.txt.

Standard library only. No network, no secrets, no input files.
"""

# This little script has one job: leave behind a single-sentence note
# from a houseplant that remembers being repotted and then forgotten.
# It keeps the wording fixed, so every run produces the exact same line,
# and drops that line into /output/entry.txt for the contest harness
# to pick up. Nothing is read in, nothing is fetched, nothing changes.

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
