"""Your Game Character's One-Line Yelp Review of How You Play.

A fantasy hero whose dignity the player keeps spending leaves a frosty
two-star review: the edgy name, the ancient prophecy, the pink traffic
cone. One constant line, written to entry.txt for the judge and printed
as-is. Deterministic by construction -- no clock, no randomness, no input.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He named me xXShadowBladeXx, sent me "
    "to fulfill an ancient prophecy in a pink traffic cone, and wonders "
    "why the kingdom won't take us seriously."
)


assert 1 <= len(LINE) <= 199, "line must fit the 199-character gate"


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
