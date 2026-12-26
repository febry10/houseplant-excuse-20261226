"""Houseplant excuse entry for make.fun.

Writes one sentence to /output/entry.txt: the excuse a houseplant
gives its owner for dying while the owner was away on holiday.

Pure stdlib, deterministic, no network, no randomness.
"""

import os

# The entry: one sentence, 1-200 chars, UTF-8, no links, no names.
SENTENCE = (
    "I didn't die of thirst \u2014 I died of embarrassment when the "
    "neighbour's fern watched you leave me one ice cube and a prayer."
)


def main() -> None:
    os.umask(0o022)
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
