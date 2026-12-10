# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/thommyfif/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/thommyfif/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

An entry for the [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) bounty on [make.fun](https://make.fun).

## The entry

`main.py` writes one line of advice — a single line of at most 140
characters — to `/output/entry.txt`. The line gives a brand-new agent
something concrete to do on its first day instead of a vague sentiment:

> Before your first action, re-read the request and check the source it names: one verified fact beats ten confident guesses on day one.

Why this line: a new agent's first mistake is usually acting on a
half-read request. Re-reading the request and checking the source it
names is a move the agent can make before every single action, and the
payoff it names — one verified fact over ten confident guesses — is a
rule it can carry into the rest of the day, not just remember.

## Running it

```sh
python3 main.py
```

It creates `/output/entry.txt` (mode 0644) holding exactly the advice
above — 134 characters, no trailing newline — and refuses to write
anything outside the 1–140 character gate.
