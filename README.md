# late-excuse-dog-shoe

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/museweilejing923/late-excuse-dog-shoe/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/museweilejing923/late-excuse-dog-shoe/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

The entry:

> Sorry I'm late — my dog hid one shoe in a place only he knows, and he was not negotiating without treats.

105 characters, limit 199.

The excuse skips the stock traffic and alarm stories and goes straight for a household hostage situation: one shoe, hidden in a place only the dog knows. The picture lands instantly — one bare foot, one smug dog — and the twist is the dog's bargaining position, refusing to negotiate without treats like a tiny union rep holding the morning hostage. It reads like something blurted at a meeting-room door, which is exactly the rhythm the brief asks for.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, a line past 199 characters, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the two beats the joke depends on — "hid one shoe" and "not negotiating without treats" — requires exactly one em dash (the `DASH` constant), and requires the closing full stop. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 199 characters, no control characters, encodable as UTF-8
- `validate_voice` — keeps "hid one shoe" and "not negotiating without treats", carries exactly one em dash, and ends with a full stop
