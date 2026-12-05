---
id: skip-reload-plugins-for-plugins-a-sessionstart-hook-or-another-terminal-installed
created: 2026-12-05
status: active
supersedes: null
category: plugins
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Skip /reload-plugins for plugins a SessionStart hook or another terminal installed

## TL;DR

Plugins installed out-of-session, including by a SessionStart bootstrap hook, are picked up by the open session without a manual reload.

## Why it matters

Bootstrap hooks that install plugins no longer need a restart or /reload-plugins step in the workflow.

## How to apply

Let a SessionStart hook run `claude plugin install` and drop any "now run /reload-plugins" instruction from the setup docs.

Checked: No mechanism claim beyond existing commands; behaviour per changelog only.

> "Improved plugins installed by `claude plugin install` in another terminal or by a SessionStart hook: an open session can now load them without `/reload-plugins`", Claude Code CHANGELOG 2.1.337

## Related

[[reload-plugins-after-a-repo-local-plugin-install]]
