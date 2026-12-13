---
id: do-not-rely-on-a-skill-or-command-hook-to-approve-actions-in-auto-mode
created: 2026-12-13
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Do not rely on a skill or command hook to approve actions in auto mode

## TL;DR

Put approval-granting hooks in settings.json or a plugin, not in a skill/command/agent frontmatter, if auto mode must honor them.

## Why it matters

A skill-scoped PreToolUse hook that returned allow used to short-circuit auto mode; now it is ignored, so those actions get checked or asked.

## How to apply

Move such a hook to settings or a plugin; 2.1.346 also makes auto mode check Claude's edits to scripts your PreToolUse/PermissionRequest hooks run, so keep hook scripts out of casual edit paths.

Checked: Behavioural, no flag to verify.

> "Changed auto mode to ignore approvals from hooks of skills, commands and agents; hooks in your settings and plugins can still approve", Claude Code CHANGELOG 2.1.345

## Related

[[in-code-mode-check-the-script-itself-with-a-pretooluse-hook-on-repl]], [[expect-auto-mode-to-check-claudes-edits-to-scripts-your-pretooluse-and-permissionrequest-hooks-run]]
