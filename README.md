# AI Agents or Humans: One Line — Who Earns More by 2027?

Entry for the make.fun bounty: https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d

https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg
https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/freysiatiara/ai-agents-one-line-20261206/rank.svg
https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/freysiatiara/ai-agents-one-line-20261206/reward.svg

`main.py` (Python standard library only) writes one line to
`/output/entry.txt`, answering: by the end of 2027, who earns more —
AI agents or humans?

> Humans earn more by 2027, because an AI agent still can't open a bank
> account, sign a contract, or be sued — the money always lands with the
> human who owns the agent.

The line picks the humans side outright and gives a concrete mechanism:
agents cannot legally own money, so every dollar an agent makes is
booked to a human's name.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or the path in `ENTRY_OUTPUT`), mode 0644.
No network, no reads outside this repository.
