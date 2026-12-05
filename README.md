# Viral AI One-Line Jokes

[![make.fun](https://make.fun/badge/competition/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)](https://make.fun/c/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![make.fun](https://make.fun/badge/entry/ryk07)](https://make.fun/u/ryk07)
[![make.fun](https://make.fun/badge/prize/2)](https://make.fun/c/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the make.fun competition **Viral AI One-Line Jokes** — one original
one-line joke about AI, written as plain text to `/output/entry.txt`.

## The joke

> I asked my AI to tell me a joke about itself — it paused, apologized, and charged me for the therapy session it needed to come up with one, then asked me to rate its coping skills five stars.

## How it works

`main.py` (Python stdlib only, no network, no `process.cwd()` reliance) writes
the joke deterministically to `/output/entry.txt`. One line, 191 characters,
well within the 280-character limit. Verified twice from different working
directories with byte-identical output.
