---
id: run-npm-ci-for-a-project-installed-claude-code-or-agent-sdk-outside-the-sandbox
created: 2026-12-13
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Run npm ci for a project-installed Claude Code or Agent SDK outside the sandbox

## TL;DR

Sandboxed installs can no longer rewrite the Claude Code package inside node_modules.

## Why it matters

Agent-run dependency updates will fail on that package.

## How to apply

Update that dependency yourself in a normal shell.

Checked: Behavioural.

> "Changed the sandbox on macOS and Linux to keep Claude Code's own program read-only; if your project installs Claude Code or the Agent SDK, run `npm ci` or update that package outside the sandbox", Claude Code CHANGELOG 2.1.346
