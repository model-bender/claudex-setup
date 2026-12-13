---
id: tell-opus-how-much-time-it-has-to-steer-parallelism
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-just-released-the-new-rules-of-how-to-prompt-it_QvQciQvf9Zo_20261209.txt
---

# Tell Claude how much time it has: Opus responds to elapsed time, and asking for speed may push it toward parallel subagents

## TL;DR

Per the post Nate Herk reads, Opus is highly responsive to elapsed time when a harness shows it, which matters when it decides how to use subagents. His reading is that asking for the job fast pushes it to parallelize, which finishes sooner but can cost more or lower quality; he had not tried it yet.

## Why it matters

Nate Herk reads that Opus is highly responsive to elapsed time when a harness shows it, which helps when Claude decides how to use sub-agents. He notes the trade: faster parallel runs can sacrifice quality or become more expensive than a slower single-window run.

## How to apply

State the time horizon in the prompt (for example, that you have 20 minutes) when you want speed. This lesson's inference: omit it when you want a slower single-window run, which he expects may be higher quality, and try both on the same task to compare cost and output. The 20 minutes example is his; the transcript gives no Claude Code setting for it.

Checked: No mechanism claim. Behaviour is relayed from a blog post and not re-tested.

## Related

[[how-many-parallel-claude-sessions-to-actually-run]]
