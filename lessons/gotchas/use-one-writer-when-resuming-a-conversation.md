---
id: use-one-writer-when-resuming-a-conversation
created: 2026-12-27
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Use one writer when resuming a conversation

## TL;DR

If the terminal warns that the same conversation is open elsewhere, keep working in just one client.

## Why it matters

The two clients start from a common history but do not see each other's new work. A second window is not a live view of the first.

## How to apply

Return to the original window or stop working there before continuing in the new one. Start a separate conversation for independent work.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed.

> "Added a notice when you resume a conversation in a terminal while it's still open in the desktop app or another terminal, because the two can't see each other's work", Claude Code CHANGELOG 2.1.354
