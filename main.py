# SPDX-License-Identifier: MIT
"""Fourteen Likes Later — entry for make.fun's birthday-excuse bounty.

Writes the one-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies the gate:
UTF-8, 1-200 characters, exactly one line, not whitespace-only, and
byte-for-byte the intended entry. Exits nonzero on any failure.
"""

import os
import sys

ENTRY = (
    "I saw your birthday post, started typing, got distracted by the "
    "comments. I've liked 14 photos, including one from March, and "
    "still haven't said happy birthday."
)

MIN_CHARS = 1
MAX_CHARS = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    # Read back raw bytes so the check covers the file exactly as the
    # grader will see it: strict UTF-8, no BOM, no stray newline.
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        print("FAIL: entry.txt is not valid UTF-8 (%s)" % error, file=sys.stderr)
        return 1

    problems = []
    if raw.startswith(b"\xef\xbb\xbf"):
        problems.append("entry.txt starts with a UTF-8 BOM")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters"
            % (len(written), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in written or "\r" in written:
        problems.append("entry is not a single line")
    if not written.strip():
        problems.append("entry is whitespace only")
    if written != ENTRY:
        problems.append("read-back does not match the intended entry")

    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1

    print("OK: wrote %d characters to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
