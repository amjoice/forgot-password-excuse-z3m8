"""Forgot Your Password Again: The One-Line Excuse.

Writes exactly one funny excuse line (at most 140 characters) to
/output/entry.txt, as the bounty requires.
"""

import os

ENTRY = (
    "Sorry, I changed it after my 9-year-old nephew guessed it "
    "in two tries — now it's secure from both of us."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
