# standup-alibi-sprint

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/museweilejing923/standup-alibi-sprint/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/museweilejing923/standup-alibi-sprint/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

The entry:

> I missed standup because my cat sat on my keyboard, joined as me, and gave a shorter update than I ever have.

109 characters, limit 180.

The excuse turns on the cat joining standup as its owner and giving a shorter update than the owner ever has. The detail is concrete — a cat on a keyboard, a meeting joined by accident — and the twist arrives inside the sentence, so the whole alibi lands in one breath. It reads as something a person would actually say out loud to their team, and the final comparison is where the laugh lands.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Three validator functions check the line's shape — including that it encodes cleanly as UTF-8, as the gate requires — its required standup-and-cat wording held in the `SUBJECT_WORDS` constant, and its closing punchline held in the `CLOSING` constant; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 180 characters, no control characters, encodes as UTF-8
- `validate_subject` — keeps every word in `SUBJECT_WORDS`: "standup", "cat", and "keyboard"
- `validate_punchline` — keeps "joined as me" and ends with `CLOSING`, "ever have."
