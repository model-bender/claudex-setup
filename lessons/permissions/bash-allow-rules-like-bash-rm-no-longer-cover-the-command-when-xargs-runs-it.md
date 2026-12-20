---
id: bash-allow-rules-like-bash-rm-no-longer-cover-the-command-when-xargs-runs-it
created: 2026-12-20
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Bash allow rules like Bash(rm *) no longer cover the command when xargs runs it

## TL;DR

Piping into xargs now needs its own allow, and 2.1.348 adds a headless fallback.

## Why it matters

Unattended `claude -p` runs that used `xargs sed` or `xargs rm` are now refused, and interactive sessions ask.

## How to apply

Rewrite such steps to call the program directly; since 2.1.348 `claude -p` and `dontAsk` mode do this themselves ("Claude now runs the program directly instead of giving up"). Adding an explicit `Bash(xargs ...)` allow rule you accept is this lesson's inference.

Checked: Changelog only; no flag to grep.

> "Changed (breaking) Bash allow rules such as `Bash(rm *)` and `Bash(sed *)` to no longer cover those commands when `xargs` runs them: they now ask, or are refused in `claude -p`", Claude Code CHANGELOG 2.1.347 and 2.1.348

## Related

[[give-headless-accept-edits-runs-an-allow-rule-for-mv-because-it-now-asks-every-time]]
