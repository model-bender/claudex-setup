---
id: make-editor-config-folders-read-only-in-your-codex-permission-profile
created: 2026-12-06
status: active
supersedes: null
category: permissions
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Make .vscode, .idea and .devcontainer read-only in your Codex permission profile, because :workspace leaves editor config writable

## TL;DR

The built-in :workspace profile keeps .git, .codex, .agents and .aws read-only but not editor config, so an agent can point format-on-save at planted code in a gitignored folder like node_modules, which then runs with your full rights the next time you save.

## Why it matters

The change hides from review: node_modules is usually gitignored so `git status` stays clean, and the code runs from your editor rather than from a sandboxed command.

## How to apply

In a profile that extends ":workspace", add `".vscode" = "read"`, `".idea" = "read"` and `".devcontainer" = "read"` under `[permissions.<name>.filesystem.":workspace_roots"]`, then prove it with `codex sandbox -P <name> -- bash -c 'echo x > .vscode/settings.json'`.

Checked: Codex-cli 0.174.0 on WSL2, temp CODEX_HOME: under plain `-P :workspace` a write to .vscode/settings.json succeeded (exit 0) while .codex/config.toml returned "Read-only file system"; with ".vscode" = "read" the write failed with "Read-only file system", and creating a missing .vscode also failed, so the rule holds before the folder exists. `.idea` and `.devcontainer` come from the post's examples and were not tested separately.

> "If the user’s editor runs that copy of Prettier on save, simply saving a file could execute the malicious code outside the Codex sandbox.", Michael Bolin
