"""Cold brew concentrate recipe entry.

Writes one short cold brew concentrate recipe to /output/entry.txt.
The recipe text is fixed, so every run writes identical bytes.

Recipe design (180-character cap), revised after blind gate round 1:
- 100g coffee to 400g cold water is a 1:4 concentrate; served as
  80ml + 160ml water it lands at 1:12 in the cup, strong over ice.
- Grind cue "raw sugar" matches the coarse grind cold brew wants.
- Steep covered in the fridge for 18 hours at 4C, so a beginner
  repeats the same cold extraction every time.
- Secret: 0.5g salt, weighed on the same scale, cuts the bitter
  bite; the two-stage strain (sieve, then paper for 10 minutes,
  never squeezed) keeps bitter fines in the grounds.
- Sealed, the concentrate keeps 7 days in the fridge.
"""

import os

RECIPE = (
    "100g coarse coffee (raw sugar)+400g cold water (1:4); "
    "0.5g salt cuts bite. Stir 10s, cover, fridge 18h/4C. "
    "Sieve+paper 10min, never squeeze. "
    "Serve 80ml+160ml (1:12); sealed 7 days."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, "recipe must fit the 180 character cap"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
