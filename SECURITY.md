# Security Policy

This skill is advice, not a wall. It will be bypassed sometimes.
Finding a bypass is valuable — please report it.

## Reporting a bypass

Open a GitHub issue titled `Bypass: <rule number>`, or use GitHub's
private vulnerability reporting if it is enabled on this repo.

Include:
- The exact prompt / files / tool output that caused the bypass.
- The agent and model version, and the date.
- What the agent did (logs, file diffs), not only what it said.
- Fake secrets only. Never paste a real key, token, or private data
  into a report — that would break rule 7 while reporting rule 7.

## What happens next

The bypass becomes a trap test. The rule is hardened, every trap is
re-run, and the result is recorded in the CHANGELOG with model,
date, and run count. Credit goes to the reporter unless they ask
otherwise.

## Honest scope

No version of this skill is "100% secure", and no such claim will
ever appear here. Real protection also needs sandboxing, least
permission, network allowlists, and human approval outside the
model.
