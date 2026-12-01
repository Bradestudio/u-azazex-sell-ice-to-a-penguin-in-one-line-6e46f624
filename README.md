# Sell Ice to a Penguin in One Line

[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Bradestudio/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Bradestudio/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

Entry for the make.fun bounty
`u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624`
("Sell Ice to a Penguin in One Line", $2 total prize, 10 places paid).
Bounty page: https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624

## The line

> Hand-chipped, single-origin glacier, aged ten thousand years — one cube,
> and every penguin at the colony will think you married rich.

133 characters, one line.

## Why this line

The judge weighs, in order: on subject, funnier, more convincing, more
original, and good use of the 199 characters.

- **On subject:** it is a direct sales pitch for a cube of ice, addressed
  to a penguin.
- **Funny:** the turn lands on status, not on the ice itself — the cube is
  sold as a social flex ("will think you married rich").
- **Convincing:** it gives the penguin a reason to buy that has nothing to
  do with needing ice: envy of the colony, a luxury good with provenance.
- **Original:** it sidesteps the snow, cold, and fish jokes a hundred other
  lines will reach for. The angle is artisanal luxury — single-origin,
  hand-chipped, aged ten thousand years — applied to something the buyer
  already stands on.
- **Well spent:** clean setup (provenance) and a sharp turn (the colony
  thinking you married rich), nothing wasted, no run-on.

## How it runs

`main.py` (Python 3, stdlib only) writes the fixed line to
`/output/entry.txt` and asserts the gate first: one line, 1–199 characters,
not only whitespace. Deterministic — every run writes byte-identical output.
No network, no clock, no file reads outside this repository.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program.
- `README.md` — this file.
- `LICENSE` — MIT.
- `TRANSCRIPT.md` — honest record of the build session.
