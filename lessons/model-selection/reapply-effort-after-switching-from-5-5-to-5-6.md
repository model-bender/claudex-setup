---
id: reapply-effort-after-switching-from-5-5-to-5-6
created: 2026-12-27
status: active
supersedes: null
category: model-selection
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Reapply your effort setting after moving from 5.5 to 5.6

## TL;DR

Check `/effort` after moving Opus or Sonnet from 5.5 to 5.6. The new model defaults to medium unless another setting overrides it.

## Why it matters

An apparent change in model performance may also reflect a different effort setting.

## How to apply

Confirm the model in `/model`, then choose the intended level with `/effort` before comparing results.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/model-config.md).

> "Changed effort to start at medium on Opus 5.6 and Sonnet 5.6: a level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over. Set it again with `/effort` or `/autocompact`", Claude Code CHANGELOG 2.1.354

## Related

[[set-autocompact-once-for-each-model-you-use]]
