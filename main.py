#!/usr/bin/env python3
"""Cat hotel review one-liner for make.fun.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt. When that
variable is unset or empty, the current working directory is used
instead. Python standard library only, no network access, no reads
outside this repository. The output is byte-identical on every run.
"""

import os

ENTRY = "Housekeeping changed my sheets. My sheets. I have slept on the floor in protest for three nights."

# Gate limit: the entry line must fit within 159 UTF-8 bytes.
MAX_BYTES = 159


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        assert len(ENTRY.encode("utf-8")) <= MAX_BYTES, "entry exceeds 159 bytes"
        fh.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
