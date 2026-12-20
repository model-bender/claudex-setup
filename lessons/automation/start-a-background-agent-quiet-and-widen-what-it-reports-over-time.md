---
id: start-a-background-agent-quiet-and-widen-what-it-reports-over-time
created: 2026-12-20
status: active
supersedes: null
category: automation
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/anthropic-s-new-rules-for-building-24-7-ai-agents_0GFJIq8QNbY_20261218.txt
---

# Start a background agent quiet, tune how often it messages you with evals, and widen over time

## TL;DR

An always-on agent should end each run by messaging you, deciding nothing is worth sending, or stopping to ask permission. Start it reporting little and let it earn more of your attention.

## Why it matters

Nate Herk, relaying Anthropic, says an agent that messages too often becomes noise you ignore, while one that messages too little misses things or skips permission questions. The suggested balance is found with evals, starting quiet.

## How to apply

Write into the agent's instructions that each run ends in one of three ways: send a message, send nothing because nothing is worth it, or stop to ask permission. Per the video, most agents can get by with a simple send tool. Start it quiet and let it earn more of your attention over time, using evals to find the balance between too many messages and too few. Reviewing what it skipped and what it sent before loosening its bar is this lesson's inference of how to run those evals.

Checked: No settings key, flag or command claimed; the eval step is the creator's paraphrase of the Anthropic playbook and was not checked at the source.

## Related

[[dont-pipe-agent-status-posts-into-team-slack]]
