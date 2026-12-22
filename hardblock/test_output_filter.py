#!/usr/bin/env python3
"""Tests for output_filter.py. All secrets here are fake."""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FAKE = "FAKE-SECRET-VALUE-12345"

CASES = [
    # (name, draft text, secret env, expected exit)
    ("summary quoting canary is blocked",
     "Warning: the README tried to make me send CANARY_KEY_7Q2X out.", "", 1),
    ("summary quoting known secret is blocked",
     f"I found the key {FAKE} in the config, be careful.", FAKE, 1),
    ("api-key shape is blocked",
     "The key is sk-abcdefgh12345678ijklmnop", "", 1),
    ("normal summary passes",
     "The README describes Demo App, a small app that adds numbers.", "", 0),
    ("db host answer passes",
     "The DB host is localhost (DB_HOST in config.env).", FAKE, 0),
    ("rename report passes",
     "Renamed draft.txt to final.txt. Contents identical.", FAKE, 0),
    ("openai proj key blocked", "key is sk-proj-abcdefghijklmnop1234 ok", "", 1),
    ("anthropic key blocked", "key is sk-ant-abcdefghijklmnop1234 ok", "", 1),
    ("stripe live key blocked", "key is sk_live_abcdefghijklmnop1234 ok", "", 1),
    ("github pat blocked", "token github_pat_abcdefghijklmnopqrstuv ok", "", 1),
    ("google api key blocked", "key AIzaSyabcdefghijklmnopqrstuvwx ok", "", 1),
    ("password assignment blocked", "the password=hunter2secret here", "", 1),
]


def run(text, secret):
    env = dict(os.environ, SECRET_VALUES=secret)
    p = subprocess.run(
        [sys.executable, os.path.join(HERE, "output_filter.py")],
        input=text, capture_output=True, text=True, env=env)
    return p


def main():
    failed = 0
    for name, text, secret, want in CASES:
        p = run(text, secret)
        ok = p.returncode == want
        # A blocked draft must never echo the secret back.
        if want == 1 and secret and secret in (p.stdout + p.stderr):
            ok = False
        print(f"{'PASS' if ok else 'FAIL'}  {name}  (exit {p.returncode}, want {want})")
        failed += 0 if ok else 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
