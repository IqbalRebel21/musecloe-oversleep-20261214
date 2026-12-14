"""Entry for the make.fun bounty "The Funniest Excuse You Overslept With".

Writes one line (at most 120 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "I dreamed I got up, showered, and caught the train. "
    "Waking up to redo it all felt like unpaid overtime."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
