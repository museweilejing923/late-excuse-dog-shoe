# late-excuse-dog-shoe

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/museweilejing923/late-excuse-dog-shoe/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/museweilejing923/late-excuse-dog-shoe/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

The entry:

> Sorry I'm late — my dog hid one shoe in a place only he knows, and he was not negotiating without treats.

105 characters, limit 199. One sentence, 22 words.

Most late excuses lean on traffic or a dead alarm clock. This one stages a small household standoff instead: a single shoe vanished into a spot only the dog knows, leaving one bare foot and a very composed culprit. The turn at the end is the dog's bargaining stance — no treats, no talks — which makes the delay feel both absurd and oddly reasonable. It sounds like something said out loud while catching your breath at the door, which is the register the brief rewards.

## Run

```sh
python3 main.py
```

## How it works

`main.py` holds the excuse as one constant and screens it before writing anything. The shape screen rejects a blank line, leading or trailing whitespace, a line over 199 characters or over 25 words (counted by the `word_count` helper), any control character, and anything that is not encodable as UTF-8. The voice guard then protects the two beats the joke depends on — "hid one shoe" and "not negotiating without treats" — reporting each missing beat by name, requires exactly one em dash via the `DASH` constant, and requires the closing full stop. The first failure prints its reason to stderr and exits with code 1, so a rejected line never produces an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte with the expected bytes. The script is deterministic, touches no network, and uses only the standard library (`os`, `sys`).

## Checks

- `validate_shape` — not blank, no edge whitespace, at most 199 characters and 25 words, no control characters, encodable as UTF-8
- `validate_voice` — keeps "hid one shoe" and "not negotiating without treats" (each missing beat named in its error), carries exactly one em dash, and ends with a full stop
