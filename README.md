# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/kertsada-cyber-crime/game-character-yelp-v2/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/kertsada-cyber-crime/game-character-yelp-v2/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the [make.fun](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) bounty **"Your Game Character's One-Line Yelp Review of How You Play"** — one line, in the voice of a game character leaving a Yelp review of how its player plays.

## The line (165 characters)

> ★ One star. He leaves me AFK mid-boss fight, hoards 400 potions he'll never drink, then rage-quits when I die. I've respawned into the same trap 47 times. Send help.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, asserting it is 1–199 characters and contains no newline.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
