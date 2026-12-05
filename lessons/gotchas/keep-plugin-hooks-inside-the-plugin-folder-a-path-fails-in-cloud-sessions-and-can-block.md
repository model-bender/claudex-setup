---
id: keep-plugin-hooks-inside-the-plugin-folder-a-path-fails-in-cloud-sessions-and-can-block
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Keep plugin hooks inside the plugin folder, a ../ path fails in cloud sessions and can block shell commands

## TL;DR

Plugin hooks that reference files above their own folder with `../` break when the plugin runs in a cloud session, and a failing hook can block Bash.

## Why it matters

Repo-local plugins that work locally can silently wedge cloud sessions because the plugin folder is the only thing delivered.

## How to apply

Bundle every script a hook calls inside the plugin directory and reference it via the plugin root variable rather than `../`; test the plugin in a cloud session before relying on it.

Checked: No mechanism claim verifiable locally (cloud behaviour); changelog text only.

> "Added support for cloud sessions loading the plugins and mods in a repository's `.claude/skills`; a hook that reaches out of its plugin's folder with `../` fails there and can block shell commands", Claude Code CHANGELOG 2.1.335
