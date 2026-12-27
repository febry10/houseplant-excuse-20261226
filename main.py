"""Houseplant excuse entry for make.fun.

Writes one sentence to /output/entry.txt: the excuse a houseplant
gives its owner for dying while the owner was away on holiday.

Pure stdlib, deterministic, no network, no randomness.
"""

import os

# The entry: one sentence, 1-200 chars, UTF-8, no links, no names.
SENTENCE = (
    "I didn't die of thirst \u2014 I died of shame while the "
    "neighbour's fern watched you leave me one ice cube and a prayer."
)


def validate(sentence: str) -> None:
    """Gate-check the entry sentence before writing it out."""
    if not sentence:
        raise ValueError("sentence must not be empty")
    if len(sentence) > 200:
        raise ValueError("sentence must be at most 200 chars")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    sentence.encode("utf-8")


def main() -> None:
    os.umask(0o022)
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    # Echo for the local run log; the file is the deliverable.
    print(SENTENCE)


if __name__ == "__main__":
    main()
