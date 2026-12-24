[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/gdd-sys/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/gdd-sys/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2

# Kitchen Perfumery: The Inspired-by Santal 33 Formula

Entry for `u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2`
($2.03 prize pool, top 5; deadline 2026-12-26 16:02 CST).

## The entry

> Santal 33-inspired eau de parfum (not the original) — 30.00g at 15% concentrate.
> Top: cardamom oil 0.30g; violet leaf absolute 0.05g.
> Heart: orris (iris) butter 0.30g; papyrus (cypriol) oil 0.20g; leather accord 0.25g.
> Base: sandalwood oil 1.60g; Polysantol 0.90g; Iso E Super 0.60g; ambroxan 0.15g; Virginia cedarwood oil 0.15g.
> Concentrate 4.50g + perfumer's ethanol 25.50g = 30.00g.
> Method: dissolve the ambroxan in the ethanol (gentle warmth, no flame); weigh base, then heart, then top notes into a glass bottle, add the ethanol, swirl. Seal, keep dark and cool 4 weeks to macerate, shaking daily the first week. Chill 24h, coffee-filter if hazy, then bottle.
> Safety: patch-test on the inner elbow and wait 24h before wearing; keep off eyes, broken or irritated skin; violet leaf and leather accord are potent — do not exceed the amounts; check your suppliers' IFRA limits; flammable, keep from children.

An inspired-by recipe, not the original: a sandalwood-led base
(sandalwood oil reinforced with Polysantol, Iso E Super and ambroxan
for the creamy, musky-woody body) under a leathery iris–papyrus heart
and a green-spiced cardamom / violet-leaf opening. Every gram is
weighable on a kitchen scale and the arithmetic is exact: top 0.35g +
heart 0.75g + base 3.40g = 4.50g concentrate, plus 25.50g ethanol =
30.00g at 15%. 909 characters, inside the 1000-character gate.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — at most 1000 characters, top/heart/base
lines present, dilution, maceration and patch-test steps stated,
"inspired / not the original" wording — and re-adds every gram amount
with `Decimal` arithmetic to prove the notes sum to the stated
4.50g concentrate at exactly 15% of 30.00g. It then writes the entry
to `/output/entry.txt` with no trailing newline and reads it back,
failing loudly if the readback differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, the gram arithmetic
per layer and overall, rejection of tampered amounts, missing
patch-test / maceration / heart sections, claiming to be the
original, and overlong text, plus a write/readback round trip.

## License

MIT — see `LICENSE`.
