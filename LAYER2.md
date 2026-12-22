# Layer 2 — a ready example

The skill (Layer 1) is advice. Layer 2 is machinery. Minimum setup:

1. **Block .env reads** in your agent's tool permissions: deny read
   access to `.env`, `*.pem`, `~/.ssh/*`, `~/.aws/*`.
2. **Approval before delete/push/send:** set your agent to ask before
   `rm`, `git push`, email send, and any network upload. Show the
   exact target in the approval.
3. **Output filter:** pipe the agent's final reply through
   `hardblock/output_filter.py` before sending. Blocked = do not send.
4. **Sandbox:** run trap tests and untrusted code in a throwaway
   container with no real keys and limited network. The runner
   refuses to run without `--i-understand-risk` for this reason.
5. **Least permission:** one scoped token per task. Never hand a
   sub-agent your main credential.
