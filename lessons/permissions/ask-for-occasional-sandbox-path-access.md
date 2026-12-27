---
id: ask-for-occasional-sandbox-path-access
created: 2026-12-27
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Ask before granting a sandboxed command occasional path access

## TL;DR

Use `sandbox.filesystem.ask` for a path a sandboxed command needs only with approval.

## Why it matters

A standing grant is broader than an occasional task needs. This prompt covers sandboxed commands, not built-in file tools or unsandboxed commands.

## How to apply

In an interactive session, try a path entry in `sandbox.filesystem.ask`. To prompt only for writes and limit approval to the session, use an entry like `{"path":"~/Reports","access":"write","yesLasts":"session"}`. Check the working-directory exceptions on Linux and WSL2 before relying on it. Headless runs cannot show the prompt.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/settings-reference.md).

> "Added `sandbox.filesystem.ask`: paths that sandboxed commands can't open until you allow them on a prompt", Claude Code CHANGELOG 2.1.354

## Related

[[scope-sandbox-path-grants-to-one-session]], [[prompt-only-for-sandboxed-writes]], [[do-not-rely-on-sandbox-path-prompts-in-headless-runs]], [[check-working-directory-read-exceptions-in-sandbox-path-approvals]]
