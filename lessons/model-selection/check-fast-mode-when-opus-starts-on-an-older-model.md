---
id: check-fast-mode-when-opus-starts-on-an-older-model
created: 2026-12-27
status: active
supersedes: null
category: model-selection
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Check fast mode when a new session opens on Opus 5.5

## TL;DR

A saved fast-mode preference can keep a new terminal or VS Code session on Opus 5.5 where 5.6 cannot run fast.

## Why it matters

The preference can change the starting model as well as its speed. A visible fast-mode setting alone does not identify the model in use.

## How to apply

Select Opus 5.6 in `/model` to use it at standard speed. Use `/fast off` if you no longer want the preference. Turning fast mode off does not switch an already-open session to 5.6.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/fast-mode.md).

> "Changed new sessions with fast mode on, in the terminal and VS Code, to stay on Opus 5.5 where Opus 5.6 can't run fast; pick Opus 5.6 in the model menu to switch", Claude Code CHANGELOG 2.1.354
