---
id: check-working-directory-read-exceptions-in-sandbox-path-approvals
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

# Check working-directory read exceptions on Linux and WSL2

## TL;DR

Before relying on `sandbox.filesystem.ask` for reads on Linux or WSL2, compare the listed path with the starting directory and added working directories.

## Why it matters

A working directory at or inside the listed path can remain readable without the prompt. This exception concerns reads, not writes.

## How to apply

Use harmless sample data to check that the expected approval prompt actually appears in the intended workspace. Checked the live settings reference on 2026-12-27 with Claude Code 2.1.358 installed, not a live sandbox test.

> "**Readable on Linux and WSL2**: the session's starting folder or an added [working directory](https://code.claude.com/docs/en/permissions.md#working-directories), if it's at or inside the path", Claude Code settings reference

## Related

[[ask-for-occasional-sandbox-path-access]]
