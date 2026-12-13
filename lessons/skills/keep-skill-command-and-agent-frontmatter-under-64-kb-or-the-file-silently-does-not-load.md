---
id: keep-skill-command-and-agent-frontmatter-under-64-kb-or-the-file-silently-does-not-load
created: 2026-12-13
status: active
supersedes: null
category: skills
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Keep skill, command and agent frontmatter under 64 KB or the file silently does not load

## TL;DR

Oversized frontmatter now blocks loading; /status names the offender.

## Why it matters

A generated skill that stuffs data into frontmatter disappears without an obvious error.

## How to apply

Run `/status` if a skill vanished; keep long text in the body or a referenced file.

Checked: Behavioural; `/status` not run.

> "Changed skills, commands, and agents from a project or plugin to not load if the frontmatter at the top of their file is over 64 KB; `/status` names the file", Claude Code CHANGELOG 2.1.340

