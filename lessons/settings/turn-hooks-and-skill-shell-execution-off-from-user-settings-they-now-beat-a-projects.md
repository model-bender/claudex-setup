---
id: turn-hooks-and-skill-shell-execution-off-from-user-settings-they-now-beat-a-projects
created: 2026-12-20
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Turn hooks and skill shell execution off from user settings: they now beat a project's settings.json

## TL;DR

A cloned repo's settings can no longer re-enable hooks or shell execution that you disabled in user settings.

## Why it matters

It closes a path where an untrusted repo undoes a user-level safety switch.

## How to apply

To keep a cloned repo's `.claude/settings.json` from turning hooks or skill shell execution back on, set `disableAllHooks: true` or `disableSkillShellExecution: true` in `~/.claude/settings.json`. A project's `settings.local.json` still overrides them.

Checked: `command grep -c -a` on the 2.1.353 binary: disableAllHooks 20, disableSkillShellExecution 1, skipWebFetchPreflight 3.

> "Changed `disableAllHooks`, `disableSkillShellExecution` and `"skipWebFetchPreflight": false` in user settings to win over a project's `.claude/settings.json`, but not over `settings.local.json`", Claude Code CHANGELOG 2.1.353

