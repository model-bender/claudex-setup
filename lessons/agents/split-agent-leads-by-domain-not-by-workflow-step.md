---
id: split-agent-leads-by-domain-not-by-workflow-step
created: 2026-12-05
status: active
supersedes: null
category: agents
tool: claude-code
sources:
  - transcripts/ray-amjad/beyond-software-factories-how-we-ll-run-coding-agents-in-2027_CmmrdJwji-Y_20261126.txt
---

# Split long-lived agents by domain, not by workflow step

## TL;DR

Do not make separate planner, builder, reviewer and verifier leads with handoffs between them. Give one lead a whole domain and keep build, review and verify as sub-agents inside the workers it delegates to.

## Why it matters

Ray Amjad says every handoff can lose something the next agent is not told. His example is his own bot: separate company-accounts and VAT bots would exchange messages on nearly every transaction, so one bot is better. Likewise an implementer lead would have to talk to a reviewer lead and a verify lead almost every day. His proxy for the split is how often one lead would have to chat with another.

## How to apply

Draw lead boundaries around areas that rarely need to talk to each other. Keep step-wise roles (build, review, verify) as sub-agents inside a single lead or worker. If two leads would message each other on most tasks, merge them.

Checked: No mechanism claim. Ray frames the rule for long-lived agent-team leads (Devin bots, and his own leads that delegate to worker sandboxes); applying it to Claude Code subagents is this lesson's inference.

