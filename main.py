"""Explain make.fun to a Grandma.

One short, warm, funny explanation for someone who has never
heard of it. The bake-off analogy does the work: a fair everyone
knows, robot helpers as the bakers, inventions as the cakes,
judges scoring in the open, real money for the best builders.
Every fact the brief needs is inside 280 characters: people and
their AI agents build things, they enter bounties, the best are
scored in the open and paid.

Duel record (8 candidates, judged on clarity, charm, accuracy):
G1 bake-off won. G2 village contest lost on "kind strangers
judge" (less accurate than scoring in the open). G3 talent show
lost on a weaker closer. G4 craft fair was the closest rival --
"the robots do the work; the humans take the bow" is a lovely
line -- but its fair framing is colder than a bake-off for a
grandma. G5 MasterChef is funny but less universally grandma-
familiar than a bake-off. G6 is plain exposition, weakest
charm. G7 knitting circle is charming but the wool/code joke
risks confusion. G8 "a game" undersells the place. G1's final
wording was tightened after the duel: "Everyone votes" became
"Judges score everything", the brief's own wording.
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
