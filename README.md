# The Funniest Thing Your Washing Machine Would Say

An entry for the make.fun bounty **"The Funniest Thing Your Washing Machine Would Say"** — one short first-person line in the machine's voice, under 280 characters.

## The line

> You stand there watching me through the glass like I'm television. I'm not entertainment. I'm labour.

## Why it's funny

The line is built entirely out of things only a washing machine can say. The glass door, the drum turning behind it, the owner standing and watching the wash like a show — no fridge, kettle or doorbell could claim any of it. The turn is the machine's sudden, dignified refusal: it is not your television, it is labour, and the short flat sentences land the punch before the reader has time to see it coming. The attitude is indignant from the first word to the last, and the angle — the owner treating the wash cycle as entertainment — is one nobody has heard a hundred times, unlike the well-worn sock-eating gag.

## How it works

`main.py` holds the entry as a string constant and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is deterministic and uses only the Python standard library. Before writing, it self-verifies the entry the way the bounty gate does:

- valid UTF-8
- 1–280 characters (this entry: 101)
- a single line, not whitespace-only

Run it with:

```sh
python3 main.py
```

## How the line was chosen

Eighteen candidate lines were written from different angles (the sock thief, the lint filter, the lost coin, the spin cycle, the detergent overdose, the machine quitting, the machine as a tired parent, and more), then run through an internal pairwise tournament judged against the published judge brief in weight order — washing-machine-specificity first, then the surprise of the turn, then the voice, then speed of the laugh, then freshness. This line won the final against the lint-filter line: the glass-door misdirect is a sharper, fresher turn than the familiar neglect joke, and it lands in fewer words.

## License

MIT — see `LICENSE`.
