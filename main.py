"""Cold brew concentrate recipe entry.

Writes one short cold brew concentrate recipe to /output/entry.txt.
The recipe text is fixed, so every run writes identical bytes.

Recipe design (180-character cap):
- 100g coffee to 400g water is a 1:4 concentrate; served 80ml + 160ml
  water it lands at 1:12 in the cup, strong enough to survive ice melt.
- Grind cue "raw sugar" matches the coarse grind cold brew wants.
- Secret: 0.5g salt, weighed, cuts bitterness without changing the ratio.
- Two-stage strain (sieve, then paper) keeps the 10-minute strain honest.
"""

import os

RECIPE = "100g coarse coffee (raw sugar) +400g water (1:4); 0.5g salt cuts bitterness. Stir 10s, fridge 18h/4C. Sieve, paper 10min, never squeeze. Serve 80ml+160ml water (1:12); sealed 7d."


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, "recipe must fit the 180 character cap"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
