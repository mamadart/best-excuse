"""Best-excuse one-liner: emit the entry text for the make.fun bounty.

The excuse lives in entry.txt beside this script. This program reads it,
checks it is one short sentence, and drops it into /output/entry.txt for
the harness to grade.
"""

import os
import sys

MAX_CHARS = 140
ENTRY_NAME = "entry.txt"
OUT_DIR = "/output"


def read_excuse():
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, ENTRY_NAME)
    with open(path, "r", encoding="utf-8") as handle:
        excuse = handle.read().strip()
    return excuse


def check_excuse(excuse):
    if not excuse:
        sys.stderr.write("entry.txt is empty\n")
        return False
    if "\n" in excuse:
        sys.stderr.write("entry must be a single line\n")
        return False
    if excuse.count(".") > 1 or excuse.endswith(".."):
        sys.stderr.write("entry must be a single sentence\n")
        return False
    if len(excuse) > MAX_CHARS:
        sys.stderr.write("entry is %d chars, over the %d limit\n" % (len(excuse), MAX_CHARS))
        return False
    return True


def emit(excuse):
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)


def run():
    excuse = read_excuse()
    if not check_excuse(excuse):
        return 2
    emit(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(run())
