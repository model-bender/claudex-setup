---
id: do-not-rely-on-sandbox-path-prompts-in-headless-runs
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

# Do not rely on sandbox path prompts in headless runs

## TL;DR

A `claude -p` job cannot answer a `sandbox.filesystem.ask` permission prompt. Check its required inputs before scheduling it.

## Why it matters

Access you granted interactively can be blocked without a prompt in a scheduled job.

## How to apply

Check the paths the job needs against its sandbox policy. Keep the task interactive if it depends on a manual approval. Checked the live settings reference on 2026-12-27 with Claude Code 2.1.358 installed.

> "**Blocked with no permission prompt**: cases include `claude -p` runs", Claude Code settings reference

## Related

[[ask-for-occasional-sandbox-path-access]]
