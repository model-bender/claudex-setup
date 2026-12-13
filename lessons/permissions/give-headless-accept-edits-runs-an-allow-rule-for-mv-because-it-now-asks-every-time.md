---
id: give-headless-accept-edits-runs-an-allow-rule-for-mv-because-it-now-asks-every-time
created: 2026-12-13
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Give headless accept-edits runs an allow rule for mv, because it now asks every time

## TL;DR

Unattended runs that move files in accept-edits mode will stall unless you add `Bash(mv *)` to allow rules.

## Why it matters

A scheduled or `claude -p` job that renames files would hang or fail on the new prompt.

## How to apply

Add the narrowest `Bash(mv ...)` allow rule your job needs; test unattended jobs after updating past 2.1.340.

Checked: Behavioural, no flag to verify.

> "Changed accept edits mode to ask before every `mv`; headless, background and scheduled runs in that mode now need an allow rule such as `Bash(mv *)`", Claude Code CHANGELOG 2.1.340
