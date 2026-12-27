---
id: put-goal-conditions-over-8000-characters-in-a-file
created: 2026-12-27
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Put /goal conditions over 8,000 characters in a file

## TL;DR

Claude Code 2.1.354 raised the inline `/goal` limit from 4,000 to 8,000 characters. Keep longer instructions in a file.

## Why it matters

The old workaround is unnecessary for a condition that fits the new limit. A longer mission still needs a short entry point.

## How to apply

Put the spec and guardrails in a file. In `/goal`, point to the file and state the observable completion condition inline. The evaluator cannot independently read the file.

The Claude Code 2.1.354 changelog gives the 8,000-character limit. On 2026-12-27 the dedicated `/goal` reference still said 4,000. The boundary was not tested interactively on the installed 2.1.358.

> "Improved `/goal`: it takes up to 8,000 characters, up from 4,000, Claude stops sooner once the goal is met, and it says when only a limit such as "or stop after 20 turns" ended the goal", Claude Code CHANGELOG 2.1.354

## Related

[[check-whether-a-goal-ended-on-its-cap-not-success]]
