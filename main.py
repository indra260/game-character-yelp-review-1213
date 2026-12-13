"""Your Game Character's One-Line Yelp Review.

The character reviews the player in one deadpan line: every rude
conversation is saved, reloaded, and chosen again anyway, and the
character remembers every discarded timeline. Deterministic by
construction -- a constant, no clock, no randomness, no input read,
so two runs in the grader sandbox agree byte for byte.
"""

import os

LINE = (
    "★★☆☆☆ He saves before every conversation, reloads if I'm rude, "
    "then picks the rude option anyway 'to see.' I remember every "
    "timeline."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
