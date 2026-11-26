"""make.fun entry: Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Standard library only,
no network, no randomness, no time dependence: the output is a fixed
string literal, so two runs are byte-identical.
"""

import os

TEXT = (
    "You read late. That is the whole of it, and it is enough. "
    "Somewhere in the house a lamp is still on \u2014 not because anyone "
    "forgot it, but because someone remembered that a person might come "
    "through this room in the dark and want to see where the chairs are. "
    "The light is small. It does not try to be the sun. "
    "It only keeps the corners soft, so nothing here asks anything of your eyes. "
    "When you finish, leave it on. "
    "It was lit for you. It will wait, "
    "the way a lit window waits for the last bus home."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
