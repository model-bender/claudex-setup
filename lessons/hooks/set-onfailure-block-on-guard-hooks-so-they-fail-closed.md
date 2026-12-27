---
id: set-onfailure-block-on-guard-hooks-so-they-fail-closed
created: 2026-10-11
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Set onFailure: "block" on Guard Hooks So a Hook That Cannot Run Stops the Action

## TL;DR

Set `onFailure` to `block` on mandatory command, HTTP and `mcp_tool` guards so a missing verdict does not let the protected action through.

## Why it matters

A guard meant to prevent a destructive push or a secret read must distinguish a successful check from a handler that never answered. An MCP server may reconnect and retry without ever delivering a verdict.

## How to apply

Set `"onFailure": "block"` on each required handler for a blocking event. Leave advisory hooks on their default policy. In a disposable setup, make the handler fail and confirm the protected action is blocked. For MCP, check what happens when neither attempt returns a verdict.

Checked against the 2.1.295 and 2.1.354 changelogs and the live hooks reference with Claude Code 2.1.358 installed. No live outage was simulated.

> "Added `onFailure: "block"` for command and HTTP hooks: a hook that can't start, times out, or exits with an unexpected code blocks the action instead of letting it through", Claude Code CHANGELOG 2.1.295

> "set `"onFailure": "block"` to block if the retry fails", Claude Code CHANGELOG 2.1.354

## Related

[[a-guard-hook-that-cannot-match-or-serialize-now-blocks-the-call]], [[make-mcp-hook-side-effects-safe-to-repeat]]
