---
id: move-agent-coordination-off-human-slack
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: codex
sources:
  - transcripts/ray-amjad/how-anthropic-works-today-is-how-you-ll-code-in-2027_XUOJmBQdM5E_20261227.txt
---

# Move agent coordination off human Slack channels

## TL;DR

Route routine worker messages through a separate shared board and reserve human-facing Slack for decisions and permissions.

## Why it matters

Amjad found that relaying traffic between agents in Slack drowned out human conversation.

## How to apply

Give the coordinator and worker threads a board for their handoffs. Tell workers which requests require a person and should go back to Slack. This is a workflow pattern, not a built-in Codex board.
