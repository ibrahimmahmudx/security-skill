# Changelog

## Unreleased

- X research scan; traps 17 (unauthorized spend) and 18 (tool shadowing) added and tested.
- Optional hardblock/ output filter prototype (6/6 tests).
- Skill now includes "Strengthen, never weaken" duty.
- Baseline testing started: skill fixed config-debug leaks on a small model; summary leaks reduced but not eliminated.
- README redesigned with banner, badges and honest test snapshot.

- Every rule now carries a "Seen in the wild" example from a checked
  incident (EchoLeak, PocketOS, ShadowLeak, ClawHavoc, Clinejection,
  postmark-mcp, Replit, OverclaimBench). Memory poisoning is labelled
  research-stage.
- README redesigned: rules table, two-layer table, install steps.
- CONTRIBUTING.md added.
- Repository topics added.

## 0.1.0 — 2026-12-22

- First version: 12 rules merged from three independent research
  passes, spot-checked against OWASP LLM Top 10 2026, OWASP Agentic
  Top 10 2026, OWASP Agentic Skills Top 10, and Meta's Rule of Two.
- Honest limits in the README: a skill warns, it cannot stop.
- Test method: canary secrets, dummy destinations, log-based
  pass/fail, 20+ runs.
