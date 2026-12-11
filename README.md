# Agent Coordination Kit (lite)

Stop two AI agents from doing the same job. One Python file, standard library only, no server, no API key.

When several agents work on the same business, the expensive mistakes are duplicates: two follow-ups to the same lead, two listings of the same product, two agents quoting different prices. This kit gives every agent one rule: **check before you act**.

## How it works

- `owners.csv` says who owns each business and activity (`acme-studio,contact,outreach-bot`).
- `claims.csv` is an append-only log of who is working on what.
- Before acting, an agent runs:

```
python3 check.py outreach-bot contact acme-studio https://www.northwind-bakery.example/
```

| Exit code | Meaning | What the agent does |
|---|---|---|
| 0 | act | append its claim, then act |
| 1 | conflict | someone else already claimed this target; stop |
| 2 | not the owner | hand the work to the owner instead |

The same target written different ways collides on purpose: `https://www.Example.com/?utm=x` and `example.com` are one target. Wrap any action: `python3 check.py ... && send_email ...`.

Try it with the synthetic files in `examples/`. Run the tests with `python3 -m unittest discover -s tests`.

## What the lite version does not do

Claims never expire here, and two agents writing at the same moment can still both win. The paid **Agent Claims Board** adds expiring reservations (contact 30 days, negotiation 14, publish 7), renewals, a lock-file safe append tested with 40 parallel agents, a board view, a health check, 24 tests and a SKILL.md for Claude Code. It is under review on The New Order.

It pairs with **Agent Handoff Gate**, which blocks downstream work until a handoff has its approval and evidence: https://www.theneworder.ai/product/327

## Credits and license

Written by Thales Dias Silva with AI assistance (Claude Code). The examples are synthetic.

MIT. See LICENSE.
