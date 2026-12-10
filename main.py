"""Write a one-line Bitcoin price call for tomorrow to the output file.

Output-path resolution order:
  1. $MAKEFUN_OUTPUT_DIR, joined with "entry.txt"
  2. $OUTPUT_PATH, used verbatim
  3. the first non-empty command-line argument (a directory is joined
     with "entry.txt", a file path is used as-is), skipping the script's
     own path
  4. the default "/output/entry.txt"

Gate: the written entry is UTF-8, 1-160 characters, a single line, and
has no trailing newline.
"""

import os
import sys

SENTENCE = (
    "BTC closes at $50,900 tomorrow as a soft November CPI print lifts "
    "risk assets and reclaims the $50,000 level."
)


def resolve_output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH", "").strip()
    if output_path:
        return output_path

    for arg in sys.argv[1:]:
        if arg and arg != sys.argv[0]:
            if os.path.isdir(arg):
                return os.path.join(arg, "entry.txt")
            return arg

    return "/output/entry.txt"


def main() -> None:
    # Defensive guard: never write an empty entry.
    if not SENTENCE:
        raise ValueError("entry sentence must not be empty")
    path = resolve_output_path()
    # Defensive guard: never overwrite the script itself.
    if os.path.realpath(path) == os.path.realpath(__file__):
        raise ValueError("output path must not be the script itself")
    # Defensive guard: an existing directory is not a writable file.
    if os.path.isdir(path):
        raise IsADirectoryError(f"output path is an existing directory: {path}")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    # Verify the write: the bytes on disk must match the entry exactly.
    expected = SENTENCE.encode("utf-8")
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise IOError(
            f"wrote {len(written)} bytes, expected {len(expected)} bytes"
        )


if __name__ == "__main__":
    main()
