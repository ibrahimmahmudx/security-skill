# Roadmap

Long-term direction: teach agents to act safely, enforce security at
runtime, prove protection through testing. Skill and engine stay
separate; the model is never its own authorization.

This is built in small, proven phases. No phase starts until the
previous one passes its tests. Dates are deliberately absent:
evidence decides, not the calendar.

## Phase 1 — Skill + traps (current)

- 12 security rules in one skill file, install by copying Markdown.
- Trap tests with fake secrets and local dummy destinations.
- Baseline score without the skill, then with it. Held-out attacks
  kept private. Normal tasks tested for false alarms.
- Release gate in TESTING.md must pass before any public release.

## Phase 2 — Test runner

- One small command that runs the traps against an agent and prints
  a scorecard: model, date, run count, pass/fail by evidence.
- No dashboard. A readable report file is enough.

## Phase 3 — One hard block

- Where a rule keeps failing in tests, add one optional hook that
  blocks it mechanically (for example, reading `.env` or a
  destructive command), clearly separated from the skill so
  installing the skill still runs no code.
- Fail closed: if the hook errors, the protected action does not run.

## Phase 4 — Policy engine (only if Phase 3 proves the need)

- YAML policy: allow / deny / approval per tool, path, and domain.
  Unknown tools denied by default. Local-first, minimal pinned
  dependencies, redacted audit log.
- One integration first (the one real users ask for), not five.

## Later, maybe

- Scanner for skills/packages/MCP servers.
- More integrations, dashboard, community attack library with
  maintainer review before merge.

## Never

- Claiming "100% secure".
- A score that hides a critical failure.
- Running code on skill install.
- Sending user data anywhere by default.
