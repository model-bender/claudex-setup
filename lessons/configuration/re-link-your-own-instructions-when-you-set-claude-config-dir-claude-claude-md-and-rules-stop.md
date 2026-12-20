---
id: re-link-your-own-instructions-when-you-set-claude-config-dir-claude-claude-md-and-rules-stop
created: 2026-12-20
status: active
supersedes: null
category: configuration
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Re-link your own instructions when you set CLAUDE_CONFIG_DIR: ~/.claude/CLAUDE.md and rules stop loading

## TL;DR

A session with CLAUDE_CONFIG_DIR set no longer reads ~/.claude instructions unless you import them.

## Why it matters

Wrapper scripts or profiles that set a separate config dir silently lose your global rules, so safety and style rules stop applying.

## How to apply

In the alternate config dir's CLAUDE.md add `@~/.claude/CLAUDE.md` and symlink its rules folder to ~/.claude/rules.

Checked: `command grep -c -a -- CLAUDE_CONFIG_DIR` on the 2.1.353 binary returned 29; the loading behaviour is from the changelog only.

> "Changed (breaking) `CLAUDE_CONFIG_DIR`: when it's set, `~/.claude` instructions stop loading. To keep them, add `@~/.claude/CLAUDE.md` to its `CLAUDE.md` and link its `rules` to `~/.claude/rules`", Claude Code CHANGELOG 2.1.347

## Related

[[config-dir-and-tmpdir-no-longer-set-from-project-settings-env]]
