---
id: validate-structured-subagent-results-before-the-tool-call
created: 2026-12-27
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Validate structured subagent output at the tool call

## TL;DR

Use `PreToolUse` matched on `StructuredOutput` for schema-backed subagent results, rather than checking `SubagentStop`.

## Why it matters

Claude Code 2.1.354 rolled back the previous release's support for blocking structured results at stop time. A guard inspecting the final text may never see the result it needs to check.

## How to apply

Observe the actual tool input before building a validator. Test it with a result that should fail and confirm that the tool call is blocked. Keep stop-time checks for the final text.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/hooks.md).

> "Reverted letting `SubagentStop` hooks block structured output or read it in `last_assistant_message` (added in 2.1.353); use a `PreToolUse` hook on `StructuredOutput`", Claude Code CHANGELOG 2.1.354
