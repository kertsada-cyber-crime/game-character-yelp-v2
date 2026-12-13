"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single Yelp-style one-line review, spoken by the game
character, rating how its player plays. Stdlib only.
"""

import os

LINE = (
    # The leading star is U+2605 BLACK STAR, part of the review text.
    "\u2605 One star. He leaves me AFK mid-boss fight, "
    "hoards 400 potions he'll never drink, "
    "then rage-quits when I die. "
    "I've respawned into the same trap 47 times. Send help."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must not contain a newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
