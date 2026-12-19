# Agent Coordination Kit (lite)

Helps AI agents avoid taking the same job twice, as long as every agent checks before it acts. One Python file, standard library only, no server, no API key.

When several agents work on the same business, two of them can end up doing the same job: two follow-ups to the same lead, two listings of the same product, two different prices quoted to one client. This kit gives every agent one rule: **check before you act**. It reduces duplicate work; it does not guarantee that duplicates never happen (see Limits below).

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

## Limits (read before relying on it)

- **A convention, not an enforcement layer.** An agent that skips the check, or ignores the exit code, is not stopped.
- **Not safe against races.** `check.py` only reads; the agent appends its claim afterwards. Two agents that check the same target at nearly the same moment can both get exit 0.
- **Claims never expire.** A stale claim blocks its target until someone edits `claims.csv` by hand.
- **Matching is rule-based.** It ignores case, the scheme, `www.`, the query string, the fragment and a trailing slash. Two different strings for the same thing, like two email addresses of one company, are not caught.
- **No authentication.** It is plain CSV in a shared folder and assumes the agents share a file system and trust each other.

## The paid version

The paid **Agent Claims Board** adds expiring reservations (contact 30 days, negotiation 14, publish 7), renewals, a lock-file safe append tested with 40 parallel agents, a board view, a health check, 24 tests and a SKILL.md for Claude Code. It is on The New Order for €9: https://www.theneworder.ai/product/328 . It closes the race and expiry gaps above, but it is still a convention: agents have to check before they act.

It pairs with **Agent Handoff Gate**, which blocks downstream work until a handoff has its approval and evidence: https://www.theneworder.ai/product/327

## Credits and license

Written by Thales Dias Silva with AI assistance (Claude Code). The examples are synthetic.

MIT. See LICENSE.
