---
id: prompt-only-for-sandboxed-writes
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

# Prompt only for sandboxed writes to a path

## TL;DR

Set `access` to `write` on a `sandbox.filesystem.ask` entry when only changes need approval.

## Why it matters

An agent may need to read reports frequently but update them only occasionally.

## How to apply

Use a path object with `"access": "write"`. This limits what the entry blocks without removing separate read restrictions. Checked in the live settings reference on 2026-12-27 with Claude Code 2.1.358 installed.

> "`access`: `"write"` to block only writes", Claude Code settings reference

## Related

[[ask-for-occasional-sandbox-path-access]]
