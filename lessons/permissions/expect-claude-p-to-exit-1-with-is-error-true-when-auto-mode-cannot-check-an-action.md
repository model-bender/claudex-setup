---
id: expect-claude-p-to-exit-1-with-is-error-true-when-auto-mode-cannot-check-an-action
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Expect claude -p to exit 1 with is_error true when auto mode cannot check an action

## TL;DR

Headless and SDK runs now fail loudly if auto mode's safety check could not run for an action, rather than finishing as success.

## Why it matters

Pipelines that treated exit 0 as done will now see failures when the classifier is unreachable, which is the correct signal but a behaviour change.

## How to apply

Handle exit 1 and `is_error` in CI wrappers and retry or escalate; set `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1` only if you deliberately accept unchecked actions.

Checked: `command grep -c -a -- 'CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR'` on the 2.1.337 binary returned 4.

> "Changed `claude -p` and SDK runs to end with `is_error: true` and exit 1 when auto mode could not check an action; set `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1` to opt out", Claude Code CHANGELOG 2.1.337

## Related

[[auto-mode-pauses-after-repeated-blocks-headless-runs-skip-the-action]]
