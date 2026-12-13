---
id: resume-a-failed-or-stopped-workflow-with-p-in-workflows-instead-of-rerunning-it
created: 2026-12-13
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Resume a failed or stopped workflow with p in /workflows instead of rerunning it

## TL;DR

A failed multi-agent workflow keeps finished agents' results; press p in /workflows to continue.

## Why it matters

Rerunning from scratch repays the tokens of every completed agent.

## How to apply

Open `/workflows`, select the failed run, press `p`.

Checked: Keypress not greppable in binary; docs not fetched (network slow).

> "Added a way to resume workflows that failed or that you stopped: press `p` in `/workflows`. Agents that had finished don't run again", Claude Code CHANGELOG 2.1.345

