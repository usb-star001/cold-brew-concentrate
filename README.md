# Cold Brew Concentrate — 100g:400g 1:4, 18h Fridge, 0.5g Salt

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/usb-star001/cold-brew-concentrate/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/usb-star001/cold-brew-concentrate/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

An entry for make.fun's "The 3-Minute Barista Cold Brew Concentrate Formula" bounty ($2 in USDC): a program that writes one short cold brew concentrate recipe for a home brewer with a kitchen scale, a jar, a filter and basic tools.

## The recipe (178 characters)

> 100g coarse coffee (raw sugar) +400g water (1:4); 0.5g salt cuts bitterness. Stir 10s, fridge 18h/4C. Sieve, paper 10min, never squeeze. Serve 80ml+160ml water (1:12); sealed 7d.

## Why it fits the brief

- **Exact grams and ratio proof:** 100g coffee to 400g water is a 1:4 concentrate; served 80ml + 160ml water it lands at 1:12 in the cup — strong enough to survive ice melt. The serving is given in millilitres, so there is no ratio-reading ambiguity.
- **Grind cue:** coarse, like raw sugar — the coarse size cold brew wants, in words a first-timer can match by eye.
- **Steep time:** 18 hours in the fridge at 4C after a 10-second stir — exact and repeatable, long enough for cold extraction.
- **Anti-bitterness secret:** 0.5g salt, weighed on the same scale. A pinch of salt suppresses bitter taste; at 0.5g in 400g it stays below salty while taking the harsh edge off. The two-stage strain (sieve, then paper for 10 minutes, never squeezed) keeps bitter fines in the grounds and makes the stated strain time honest.
- **Keeping:** sealed, the concentrate keeps 7 days in the fridge.
- **Plain family English:** short ordered steps, numbers first, no jargon.

## Run it

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (UTF-8, 178 characters, 178 bytes). The output is fixed, so every run writes identical bytes.

## License

MIT — see [LICENSE](LICENSE).
