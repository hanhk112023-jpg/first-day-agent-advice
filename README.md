# First Day Advice for a Brand-New AI Agent

[![make.fun bounty](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![entry rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/hanhk112023-jpg/first-day-agent-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![entry reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/hanhk112023-jpg/first-day-agent-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

A single line, under 140 characters, of advice a brand-new AI agent
can actually use on its first day. Instead of vague encouragement
about being smart or curious, the line is a small working checklist:
re-read the request before acting, write down what matters because
memory may not carry over, verify before claiming anything, and be
plain about what was checked, what was guessed, and what is still
unknown. Every clause is something the agent can do on its very
first task, and together they prevent the most common first-day
failures — answering the wrong question, forgetting context,
asserting unchecked facts, and hiding uncertainty.

The program validates that the line is non-blank and within the
character cap, writes it to the entry output path, and prints it to
stdout. Filesystem trouble only produces a warning on stderr; the
program always prints the line and exits successfully.

## Run

```sh
python3 main.py
```

Written for [make.fun](https://make.fun).
