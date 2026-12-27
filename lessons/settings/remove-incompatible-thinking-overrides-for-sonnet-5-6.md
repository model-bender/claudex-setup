---
id: remove-incompatible-thinking-overrides-for-sonnet-5-6
created: 2026-12-27
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Remove incompatible thinking overrides for Sonnet 5.6

## TL;DR

Check `CLAUDE_CODE_EXTRA_BODY` for `thinking` set to `disabled` or `between_tools` before using Sonnet 5.6.

## Why it matters

The `sonnet` alias can start selecting a new model without a launcher edit. An old override then causes a request error.

## How to apply

Remove the incompatible thinking override. If you deliberately need `between_tools`, use Sonnet 5.5 where it is still available.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed.

> "Changed (breaking) `sonnet`: Sonnet 5.6 gives an error if `CLAUDE_CODE_EXTRA_BODY` sets thinking to `disabled` or `between_tools`; drop that setting, or pin Sonnet 5.5, which accepts `between_tools`", Claude Code CHANGELOG 2.1.354
