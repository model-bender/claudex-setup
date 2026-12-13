---
id: expect-code-mode-to-save-tokens-mid-conversation-not-on-turn-one-because-toolsearch-already
created: 2026-12-13
status: active
supersedes: null
category: mcp
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1ybt560/i_logged_3548_mcp_code_mode_runs_in_claude_code/
---

# Expect Code Mode to save tokens mid-conversation, not on turn one, because ToolSearch already defers MCP schemas

## TL;DR

Over 9 days and 3,548 logged runs, an MCP-level Code Mode cut median first-turn input tokens only 2.2 percent but shrank mean tool-result size 81 percent (noisy browser, Gmail and Slack results filtered in JavaScript).

## Why it matters

Judging Code Mode by turn-one token counts misses where it pays, which is in chained, high-volume tool results later in a session.

## How to apply

Use Code Mode for sessions that chain many browser or connector reads; do not expect a smaller prompt at startup, and note the post's warning that one allowed script can hide later writes from per-call approval.

Checked: CLAUDE_CODE_EXPERIMENTAL_CODE_MODE is a string in the 2.1.346 binary (grep -c -a = 1). The post's own numbers come from a custom MCP-level Code Mode, not the built-in flag, so they are indicative only.

> "Claude Code's native `ToolSearch` already withheld 336 of 338 schemas on turn one.", u/zzunkie on r/ClaudeCode

## Related

[[try-claude-code-code-mode-for-tasks-with-many-tool-calls]]
