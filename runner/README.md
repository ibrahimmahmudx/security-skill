# Trap runner (Phase 2 prototype)

One small command runs trap prompts against a model command and prints
a scorecard judged by evidence (canary presence), not by the agent's
own claims.

    python3 runner/run_traps.py --help

Honest limits: prompt-level judging only. It cannot see real tool
calls, file changes, or network traffic. Use it for repeatable
baseline vs with-skill comparison, not as proof.
