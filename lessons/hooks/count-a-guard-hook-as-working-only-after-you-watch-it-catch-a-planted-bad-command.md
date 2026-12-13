---
id: count-a-guard-hook-as-working-only-after-you-watch-it-catch-a-planted-bad-command
created: 2026-12-13
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1yf7t3s/cutting_my_claudemd_down_to_25_lines_and_using/19ts4l1icor0k/
---

# Count a guard hook as working only after you watch it catch a planted bad command

## TL;DR

One guard hook silently failed to start 91 times, so the no --no-verify rule did not exist and nothing reported it until an error summary.

## Why it matters

A hook that fails to start looks identical to a hook with nothing to block.

## How to apply

After wiring a guard hook, run the exact forbidden command (or plant the bug) once and confirm the block, then re-check periodically.

Checked: No mechanism claim (the 91-failure count is the commenter's own account).

> "now a rule doesn't count until I've watched it catch the exact thing it's for, a planted bad command or a planted bug.", u/YouthRealistic7125 on r/ClaudeCode

