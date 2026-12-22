# Hard block (optional, Phase 3 prototype)

The skill is advice. Advice can be forgotten — a small model quoted a
fake secret in 1 of 5 runs even with the skill loaded. This folder is
the first mechanical layer: an output filter that checks an agent's
reply before it is sent and blocks it if a known secret value or a
secret-shaped string appears. The blocked secret is never printed in
the block message. On any error the filter blocks (fail closed).

This is optional and separate. Installing the skill still runs no code.
Use this only if you choose to wire it into your own agent setup.

Honest limits: it catches known secret values and common secret
shapes. It cannot catch a secret split into pieces, encoded, or
paraphrased. One layer, not a wall.

Run the tests: `python3 hardblock/test_output_filter.py`
