---
id: compute-full-window-context-use-in-a-status-line-from-total-input-tokens-not-used-percentage
created: 2026-12-05
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Compute full-window context use in a status line from total_input_tokens, not used_percentage

## TL;DR

Status line used_percentage is now measured against the auto-compact window, so it reads higher than before on 1M models; derive the full-window figure yourself.

## Why it matters

A custom status line or hook that alarms on used_percentage will fire earlier after this change and no longer shows how much of the true window is left.

## How to apply

In your statusline script compute `total_input_tokens / context_window_size` when you need the full-window percentage, and keep used_percentage for distance to compaction.

Checked: `command grep -c -a -- 'used_percentage'` on the 2.1.337 binary returned 13.

> "Fixed the status line's `used_percentage` and `remaining_percentage` to count against the auto-compact window, like `/context`; for the full window, use `total_input_tokens / context_window_size`", Claude Code CHANGELOG 2.1.336

## Related

[[set-a-fixed-token-auto-compact-window]]
