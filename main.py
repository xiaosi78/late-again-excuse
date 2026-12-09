#!/usr/bin/env python3
"""Write one late-for-work excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. The entry is a single sentence, written as bytes
with no trailing newline. The grader reads entry.txt, not stdout.
"""

import argparse
import hashlib
import os
import sys

SENTENCE = (
    "My car died at the lights, I pushed it two blocks in the rain, "
    "flagged down a bus, and the driver was my boss, who waved and "
    "kept driving."
)

MAX_CHARS = 140


def validate(text):
    """Check the sentence against the sealed scorer's gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "sentence must be 1 to %d characters, got %d"
            % (MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must not contain a newline")
    if not text.isascii():
        raise ValueError("sentence must be pure ASCII")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    return text.encode("utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the late-for-work excuse to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Write entry.txt to this path instead of $MAKEFUN_OUTPUT_DIR.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Only validate the sentence, do not write anything.",
    )
    args = parser.parse_args(argv)

    data = validate(SENTENCE)

    if args.check:
        print("check ok: %d chars, %d bytes" % (len(SENTENCE), len(data)))
        print("sha256: %s" % hashlib.sha256(data).hexdigest())
        return 0

    if args.out:
        out_path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
        out_path = (
            out_dir
            if out_dir.endswith("entry.txt")
            else os.path.join(out_dir, "entry.txt")
        )

    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: entry.txt bytes differ")

    print("wrote %s: %d bytes" % (out_path, len(written)))
    print("sha256: %s" % hashlib.sha256(written).hexdigest())
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
