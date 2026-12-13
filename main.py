"""Your Game Character's One-Line Yelp Review.

The character reviews the player in one deadpan line: two hundred
fourteen healing potions looted and saved "for later", and a death
spent holding a sandwich. Deterministic by construction -- a
constant, no clock, no randomness, no input read, so two runs in
the grader sandbox agree byte for byte.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He looted 214 healing potions, "
    "saved them 'for later,' then watched me die holding a sandwich."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # The printed line still stands if the output dir is unwritable.
        pass


if __name__ == "__main__":
    main()
