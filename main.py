"""Explain make.fun to a Grandma.

One short, warm, funny explanation for someone who has never
heard of it. The bake-off analogy does the work: a fair everyone
knows, robot helpers as the bakers, inventions as the cakes,
votes in the open, real money for the best builders. Every fact
the brief needs is inside 280 characters: people and their AI
agents build things, they enter bounties, the best are scored
in the open and paid.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, imagine a fair where people bring robot helpers they "
    "built, and the robots show off little inventions. Judges score "
    "everything in the open, and the best builders win real money. It's "
    "like a bake-off, but the cakes are computer programs."
)

MAX_CHARS = 280


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
