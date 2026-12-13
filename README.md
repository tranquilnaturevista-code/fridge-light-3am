# Your Fridge Light Saw Everything at 3 A.M.

[![Your Fridge Light Saw Everything at 3 A.M.](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/tranquilnaturevista-code/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/tranquilnaturevista-code/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

Entry for the [make.fun bounty "Your Fridge Light Saw Everything at 3 A.M."](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d) ($2, 3 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt`, spoken by
the fridge light at 3 a.m.:

> At 3 a.m. I lit you eating Dad's cold meatloaf sandwich, mumbling 'label said eat me,' blaming Mia at breakfast — the label said 'Dad,' in your handwriting.

Every required element is explicit: the light's voice ("I lit you"),
the concrete leftover (Dad's cold meatloaf sandwich), the excuse
mumbled mid-bite ("label said eat me"), and who gets blamed at
breakfast (Mia). The last clause turns the line: the label never said
"eat me" — it said "Dad", in the eater's own handwriting — so the
excuse was invented and the blame was planted by the same hand the
light was shining on.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 156
characters of UTF-8 text (158 bytes), within the 1–160 character
gate, on a single line. The program validates the line against the
gate before and after writing and fails loudly if it ever breaks.
