"""The 3 A.M. Refactor Commit Message, in One Line.

Stdlib-only entry: writes the one-line commit message to
/output/entry.txt, exactly as the competition kit requires,
then reads it back to verify the bytes on disk.
"""

import os

ENTRY = (
    "refactor(naming): at 03:12 I renamed every `data2` to a feeling, "
    "so now `regret` validates users and `hope` retries the payment "
    "queue twice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt read-back does not match the entry text")


if __name__ == "__main__":
    main()
