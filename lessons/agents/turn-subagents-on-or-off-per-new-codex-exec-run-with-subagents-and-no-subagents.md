---
id: turn-subagents-on-or-off-per-new-codex-exec-run-with-subagents-and-no-subagents
created: 2026-12-20
status: active
supersedes: null
category: agents
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.179.0
---

# Turn subagents on or off per new codex exec run with --subagents and --no-subagents

## TL;DR

New local `codex exec` threads take `--subagents` or `--no-subagents`, so a script decides whether the run may fan out to subagents.

## Why it matters

A headless job that must stay single-threaded and predictable (CI, cost-capped runs) or one that should delegate can say so on the command line, with no config edit.

## How to apply

Add `--no-subagents` to cost-sensitive or deterministic `codex exec` jobs and `--subagents` to ones that benefit from delegation; the choice persists on resume and fork.

Checked: `codex exec --help` on 0.179.0 lists `--subagents` ("Enable subagent tools by default for a new local thread") and `--no-subagents` ("The thread can retain this choice on resume and fork"; features.multi_agent_v2 takes precedence).

> "#68365 Add subagent flags for new local `codex exec` threads @bc-openai", openai/codex release notes 0.179.0

