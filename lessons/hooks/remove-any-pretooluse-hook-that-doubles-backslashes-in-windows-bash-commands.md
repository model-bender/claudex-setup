---
id: remove-any-pretooluse-hook-that-doubles-backslashes-in-windows-bash-commands
created: 2026-12-13
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Remove any PreToolUse hook that doubles backslashes in Windows Bash commands

## TL;DR

A workaround hook that doubled backslashes for Windows paths is now harmful; delete it.

## Why it matters

Since 2.1.340 Bash treats backslashes like Git Bash, so a hook that pre-escapes them double-escapes and can point `rm` at the wrong path.

## How to apply

Grep your Windows settings.json hooks for backslash-doubling logic and remove it; also check skills for commands with two backslashes in a row (2.1.340 note).

Checked: No binary mechanism (behavioural change); quote read from the saved changelog slice.

> "Windows: Changed Bash to refuse most commands whose backslashes a `PreToolUse` hook doubled. Remove such a hook: since 2.1.340 it isn't needed, and it can make `rm` delete the wrong files", Claude Code CHANGELOG 2.1.341
