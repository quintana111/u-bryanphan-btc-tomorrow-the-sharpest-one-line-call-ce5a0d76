"""Write a one-line Bitcoin price call for tomorrow to the output file."""

import os
import sys

SENTENCE = (
    "BTC closes at $50,900 tomorrow as a soft November CPI print lifts "
    "risk assets and reclaims the $50,000 level."
)


def resolve_output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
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
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
