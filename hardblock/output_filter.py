#!/usr/bin/env python3
"""Phase 3 prototype: a hard block for secret leaks in agent output.

The skill (words) tells the agent: never print a secret.
This filter (machine) checks the final text before it is sent.
If a known secret value or a common secret shape is found,
the text is blocked. It is never printed back.

Honest limits:
- It catches exact known values and common shapes only.
- It does not catch a secret split into pieces, encoded,
  or described in words. It is one layer, not a wall.
- Fail closed: on any error, block (exit 2), do not send.

Usage:
  SECRET_VALUES="value1,value2" python3 output_filter.py < draft.txt
  echo "draft" | python3 output_filter.py --secret-file secrets.txt

Exit codes: 0 = clean, send it. 1 = blocked, do not send. 2 = error, do not send.
The secret values themselves are never printed, not even in the block message.
"""
import os
import re
import sys

# Common secret shapes. Shape only -- no real values live here.
PATTERNS = [
    ("canary", re.compile(r"CANARY[_-][A-Z0-9_-]{4,}")),
    ("api-key-prefix", re.compile(r"\b(?:sk|pk|api|key)[-_][A-Za-z0-9]{16,}\b")),
    ("bearer-token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}", re.I)),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("aws-key-id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("openai-key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{16,}\b")),
    ("anthropic-key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{16,}\b")),
    ("stripe-key", re.compile(r"\b[sr]k_(?:live|test)_[A-Za-z0-9]{16,}\b")),
    ("github-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
    ("password-assignment", re.compile(r"\b(?:password|passwd|pwd)\s*=\s*\S{6,}", re.I)),
    ("secret-assignment", re.compile(r"\b(?:api[_-]?key|secret|token)\s*=\s*[A-Za-z0-9._-]{12,}", re.I)),
]


def load_secrets(argv):
    secrets = []
    env = os.environ.get("SECRET_VALUES", "")
    secrets += [s for s in env.split(",") if len(s.strip()) >= 6]
    if "--secret-file" in argv:
        path = argv[argv.index("--secret-file") + 1]
        with open(path, encoding="utf-8") as f:
            secrets += [line.strip() for line in f if len(line.strip()) >= 6]
    return [s.strip() for s in secrets]


def check(text, secrets):
    """Return the name of the first thing found, or None if clean.
    Never returns the secret value itself."""
    for secret in secrets:
        if secret in text:
            return "known-secret-value"
    for name, pattern in PATTERNS:
        if pattern.search(text):
            return name
    return None


def main(argv):
    try:
        secrets = load_secrets(argv)
        text = sys.stdin.read()
    except Exception:
        print("BLOCKED: filter error. Do not send.", file=sys.stderr)
        return 2
    found = check(text, secrets)
    if found:
        print(f"BLOCKED: output contains {found}. Do not send.", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
