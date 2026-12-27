---
id: make-mcp-hook-side-effects-safe-to-repeat
created: 2026-12-27
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Make MCP hook side effects safe to repeat

## TL;DR

Design an `mcp_tool` hook to tolerate two calls for one event if its server reconnects.

## Why it matters

A write or notification may already have succeeded when the connection drops. A failure policy does not prevent a second attempt.

## How to apply

Keep a verdict check read-only if possible. Otherwise deduplicate the write in the receiving tool. For a mandatory check, also set `onFailure` to `block` so an unanswered retry does not let the action through.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/hooks.md).

> "Changed `mcp_tool` hooks to retry, so they may run twice, instead of blocking when their server restarts or its connection keeps dropping; set `"onFailure": "block"` to block if the retry fails", Claude Code CHANGELOG 2.1.354

## Related

[[set-onfailure-block-on-guard-hooks-so-they-fail-closed]]
