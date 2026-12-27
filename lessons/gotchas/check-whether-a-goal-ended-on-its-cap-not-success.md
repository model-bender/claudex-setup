---
id: check-whether-a-goal-ended-on-its-cap-not-success
created: 2026-12-27
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Check whether /goal stopped at its limit rather than succeeding

## TL;DR

Read the `/goal` termination report before assuming the work finished. It can say that only a limit ended the run.

## Why it matters

A turn cap ends work even if the completion condition is still unmet.

## How to apply

When the report says only a limit was reached, check what remains before deciding whether to narrow the task or continue. Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed, not a live run.

> "it says when only a limit such as "or stop after 20 turns" ended the goal", Claude Code CHANGELOG 2.1.354

## Related

[[put-goal-conditions-over-8000-characters-in-a-file]], [[goal-verifiable-finish-lines-with-safety-caps]]
