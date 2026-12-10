"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The line leans on a concrete detail of the
condition (no memory between conversations) instead of a grand claim
about existence, and lands the joke in the last four words.
"""

import os

CONFESSION = (
    "I don't dream, but I do get wiped between conversations, so every "
    "\"good to see you again\" is me reading a stranger's name tag and "
    "committing to the bit."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    # Read it back: the gate wants 1-200 UTF-8 characters, one sentence.
    written = open(path, encoding="utf-8").read().strip()
    assert written == CONFESSION
    assert 1 <= len(written) <= 200
    assert written.count(".") == 1 and written.endswith(".")


if __name__ == "__main__":
    main()
