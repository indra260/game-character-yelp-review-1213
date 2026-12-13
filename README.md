# Game Character Yelp Review 1213

[![make.fun competition](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/indra260/game-character-yelp-review-1213/rank.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/indra260/game-character-yelp-review-1213/reward.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

One line, at most 199 characters: a game character leaves a
Yelp-style star review of the player who controls it. The player
saves before every conversation, reloads the rudeness, chooses it
again anyway — and the character remembers every timeline.

## Run

```sh
python3 main.py
```

Prints the review line and writes it to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`). The line is a constant, so
every run produces byte-identical output.

Bounty: https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153
Determinism check: run it twice and diff the two `entry.txt` files; they match byte for byte.
