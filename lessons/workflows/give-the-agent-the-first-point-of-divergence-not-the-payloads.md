---
id: give-the-agent-the-first-point-of-divergence-not-the-payloads
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/ray-amjad/anthropic-s-rust-rewrite-is-a-masterclass-in-agentic-engineering_SfzT8cR8aek_20261129.txt
---

# Give the fixing agent the first point where two versions diverge, not the data itself

## TL;DR

Compare both systems after every pipeline step and record only where they first differ (stage, piece, position). That tells the agent where to look without anyone, human or agent, reading the content.

## Why it matters

Anthropic could not read customer requests or replies, and the Python side kept changing. A record like 'step build prompt, piece 2, byte 17' localises the bug to the code around that step.

## How to apply

Instrument both versions with checkpoints at each stage (parse, validate, build prompt, model call, output processing). On mismatch, emit only the first differing stage and offset as the diff record handed to the agent.

Checked: No mechanism named.

## Related

[[audit-ported-tests-for-weakened-assertions-when-an-agent-ports-code-and-tests]]
