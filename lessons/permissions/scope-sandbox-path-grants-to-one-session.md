---
id: scope-sandbox-path-grants-to-one-session
created: 2026-12-27
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
  - https://code.claude.com/docs/en/settings-reference.md
---

# Limit a sandbox path approval to one session

## TL;DR

Set `yesLasts` to `session` on a `sandbox.filesystem.ask` entry to remove the option to save that approval for future sessions.

## Why it matters

A task may need repeated access now without needing a standing grant for later work.

## How to apply

Use an object for the path in the ask list and include `"yesLasts": "session"`. This controls the interactive prompt for sandboxed commands, not built-in file tools. Checked the live settings reference on 2026-12-27 with Claude Code 2.1.358 installed.

> "`yesLasts`: `"session"` to remove the choice to save your approval for later sessions", Claude Code settings reference

## Related

[[ask-for-occasional-sandbox-path-access]]
