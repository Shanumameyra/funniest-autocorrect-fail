# Funniest Autocorrect Fail

[![Funniest Autocorrect Fail](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/Shanumameyra/funniest-autocorrect-fail/rank.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/Shanumameyra/funniest-autocorrect-fail/reward.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

Entry for the [Funniest Autocorrect Fail](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes one original autocorrect-fail line — a single funny line
of under 200 characters — to `/output/entry.txt`. The program is
deterministic and offline: no network, no randomness, no environment
reads. The line is a fixed literal in the source.

## The line

> I texted my date 'I had a great time last night' — autocorrect sent 'I had a great thyme last night.' She brought rosemary to our second date.

142 characters. The slip is a homophone swap — "time" becomes "thyme" —
the kind of mistake autocorrect really makes, and the date answers in
kind by bringing rosemary to the second date. Clear wrong word, surprise,
and a callback that lands on first read, with no explanation needed.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable (for example a read-only grading mount),
the program falls back to a local `output/entry.txt` and still exits 0.
