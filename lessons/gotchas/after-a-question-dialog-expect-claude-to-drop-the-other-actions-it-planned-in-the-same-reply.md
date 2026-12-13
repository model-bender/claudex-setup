---
id: after-a-question-dialog-expect-claude-to-drop-the-other-actions-it-planned-in-the-same-reply
created: 2026-12-13
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# After a question dialog, expect Claude to drop the other actions it planned in the same reply

## TL;DR

A question now pauses the whole batch, so side-effect steps queued behind it are re-decided with your answer.

## Why it matters

Prompts that rely on "ask me, and meanwhile do X" no longer do X.

## How to apply

Put independent actions before the question turn, or tell Claude to run them first.

Checked: Behavioural.

> "Changed what happens after Claude asks you a question: other actions that it had planned in the same reply no longer run, and Claude decides again with your answer", Claude Code CHANGELOG 2.1.345
