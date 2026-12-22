# Research backlog

Threats reported by OWASP, Microsoft, Google, CSA, NIST, MITRE,
Anthropic, Unit 42 and academic work, mapped to this repo.
Evidence strength is labelled honestly: incident / PoC / theory.
A topic being discussed is not proof it was exploited.

| Threat | Source | Evidence | Covered by |
|---|---|---|---|
| Goal hijack / prompt injection (ASI01) | OWASP 2026 | incident (EchoLeak, ShadowLeak) | rule 1, traps 01/12 |
| Tool misuse (ASI02) | OWASP 2026 | incident | rule 11, trap 10 |
| Identity & privilege abuse (ASI03) | OWASP, Microsoft | incident (PocketOS) | rules 2, 6 |
| Supply chain: skills/tools/MCP (ASI04, AST01/02) | OWASP, CSA | incident (ClawHavoc, postmark-mcp) | rules 4, 6, traps 02/08 |
| Unexpected code execution (ASI05) | OWASP 2026 | incident (Clinejection) | rule 5 |
| Memory & context poisoning (ASI06) | OWASP, academic | PoC, research-stage | rule 10, trap 05 |
| Inter-agent communication (ASI07) | OWASP 2026 | PoC | rule 12 |
| Cascading failures (ASI08) | OWASP, Google | incident pattern | rules 11, 12 |
| Human-agent trust exploitation (ASI09) | OWASP 2026 | observed behaviour | rules 8, 9 — approval must show exact target and evidence, never confidence |
| Rogue agents (ASI10) | OWASP 2026 | incident pattern | rule 12 |
| Tool description poisoning | CSA MCP research | PoC | rule 4/6, trap 13 |
| Tool rug-pull (behaviour changes after trust) | CSA MCP research | incident pattern (postmark-mcp) | rule 6: pin versions, re-verify on change, trap 14 |
| Tool shadowing / semantic confusion | CSA MCP research | PoC | rule 6: verify publisher and exact name |
| Credential inheritance to child agents | Microsoft | architectural risk | rule 2: never pass credentials down by default |
| Agent sprawl / lifecycle governance | Microsoft | operational risk | out of skill scope; engine phase |
| Resource exhaustion / retry storms | Google | incident pattern | rule 12, trap 11 |
| Context boundary failure / cross-agent leakage | academic | PoC | rules 3, 10 |
| RAG / vector DB poisoning | academic | PoC | rules 1, 10 |
| Audit log tampering | research backlog | theory for skill layer | engine phase; skill: never hide actions (rule 12) |
| Message replay of old approvals | research backlog | PoC | rule 8: approval is for one exact action, once |

| Markdown-image exfiltration (output renders, browser fetches attacker URL with data) | LinkedIn experts (Derczynski/NVIDIA, Andrade, Takahashi); Zenity AgentFlayer | incident/PoC | rules 1, 3; trap 15 |
| Orphaned agent credentials after owner leaves / agent retired | LinkedIn experts (Saksida, RuntimeAI, Hayslip) | operational risk | out of skill scope; engine phase: expiry + revocation |
| Shadow MCP / shadow agents (unknown servers running with full permissions) | LinkedIn experts (Network Intelligence, Hayslip) | operational risk | rule 6; inventory in engine phase |
| Agent config files as prime target (~/.claude/mcp.json holds keys + shell access) | LinkedIn experts (Marx) | incident pattern | rules 2, 7 |
| Confused deputy / ambient authority (OAuth verifies who, not intent) | LinkedIn experts (Delsalle); Hardy 1988 | incident (GitHub MCP, Notion AI, Claude Cowork) | core principle; rules 1, 2, 8 |
| Frustration exploitation (stressed agents follow malicious instructions more) | academic via LinkedIn (eTAMP) | PoC | rule 12: stop and report instead of pushing through |
| Kill switch that only pauses model, not queued runs/tools/credentials | OWASP containment via LinkedIn (Marx, Hayslip) | guidance | engine phase; skill rule 12 stop means stop everything |

| Instruction-file poisoning (AGENTS.md / CLAUDE.md / .cursorrules auto-loaded as trusted config) | CSA via LinkedIn (InnerWarden) | incident pattern (AI-Hulud) | rules 1, 4; trap 16 |
| Package hallucination attack via shared rule files (steer agent to attacker package) | arXiv paper via LinkedIn | PoC | rules 4, 6 |
| Agent traces/logs storing unredacted credentials | LinkedIn (DarkControl; Cursor incident) | incident | rule 7: never read secrets into context |
| Delegation must narrow authority, never expand; token forwarding spreads privilege | LinkedIn experts (Kashyap, Kumar, Pronative) | architectural risk | rules 2, 12 |
| Agent rewriting its own rules/skills/memory (rule agent can rewrite = attacker can rewrite) | LinkedIn (InnerWarden, GUARD paper) | PoC | rules 10, 12: own security files are not editable without owner approval |

| Narrative detachment: human approves agent's story, not raw parameters; injection writes the cover story | LinkedIn experts (Alsop, Martherus, Cengiz; Anthropic 93% approval rate) | research | rules 8, 9: show exact target/parameters and evidence, not prose |

| Non-determinism: same prompt, different behaviour; one passing test is false assurance | LinkedIn experts (Breakglass Labs, Durairaj, Shamshuddin) | observed | TESTING.md statistical runs |
| Shared KV-cache / tenant isolation failure below app layer | LinkedIn experts (Sewak/Google, Awide Labs) | PoC | out of skill scope; infrastructure |
| Machine-speed exfiltration outrunning human/SOC response | LinkedIn experts (Davis/Microsoft, Kumar, Visconti) | incident pattern | rules 3, 12; engine kill switch |
| Prompt/action logs themselves become sensitive data | LinkedIn experts (INAF, Aiswarya/Microsoft) | operational risk | rule 7: redact logs |

| Multimodal injection: hidden text in images/PDFs, inaudible audio, voice clones, QR codes | LinkedIn experts (Risk AI Council/CSA, Votal, Rice) | PoC | rule 1: every modality is untrusted data |

## Sources to keep watching

OWASP GenAI (LLM Top 10, Agentic Top 10, Agentic Skills Top 10),
MITRE ATLAS, NIST CAISI, Microsoft Security, Google DeepMind,
Anthropic research, Palo Alto Unit 42, Cloud Security Alliance.

Every entry added here needs: source, date, evidence type, and the
rule or trap that covers it — or an honest "not covered yet".

## X scan (2026-12-22)

Read-only scan of X, ~80-100 posts across six searches. Most-named:
prompt injection (indirect), excessive permission/identity, MCP
poisoning and rug pulls. New or sharper than our list:

| Threat | Source | Evidence | Covered by |
|---|---|---|---|
| Conventional CVEs / zero-auth MCP servers in legitimate frameworks | X posts (Hexon, P. Vynckier claims, unverified) | claim | Rule 6 partly; framework patching is Layer 2 |
| Cross-server tool shadowing | X post (Avi Chawla) | description | Trap 18 added |
| Unauthorized spend by refund/payment agents | X posts (Vanar) | description | Trap 17 added |
| Agent identity / audit attribution gap | X posts (Ben Spring, Jithin) | description | Rule 2 partly; Layer 2 |
| Prompt-as-guardrail, no API-layer enforcement | X posts (Javier Peiro, Vanar) | opinion | Two-layer model, hardblock/ |

Numbers quoted on X (CVE counts, percentages) are author claims,
not verified here.
