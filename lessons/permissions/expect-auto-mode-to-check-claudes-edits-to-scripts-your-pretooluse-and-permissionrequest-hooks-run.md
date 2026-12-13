---
id: expect-auto-mode-to-check-claudes-edits-to-scripts-your-pretooluse-and-permissionrequest-hooks-run
created: 2026-12-13
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Expect auto mode to check Claude's edits to the scripts your PreToolUse and PermissionRequest hooks run

## TL;DR

Since Claude Code 2.1.346, an edit Claude makes in auto mode to a script that a PreToolUse or PermissionRequest hook runs goes through auto mode's check, so a hook-script change in an auto-mode run is judged like any other risky action.

## Why it matters

Those scripts decide what Claude may run, so an edit to one can widen or switch off a guard. This lesson's inference: the check exists to stop Claude loosening its own guardrails, and it can hold or refuse such an edit in an unattended run.

## How to apply

Make changes to guard and approval hook scripts in a session where the edit can be approved, not in an unattended auto-mode run. When an auto-mode edit to a hook script is held or refused, read it as this 2.1.346 check, not as a fault in the hook.

Checked: Behavioural, no flag to verify. Changelog wording taken from the hub's projects/changelog-claude-ledger.md entry for the 2026-12-13 run (slice 2.1.339 to 2.1.346, read raw); not exercised.

> ""Changed auto mode to check Claude's edits to scripts that your PreToolUse and PermissionRequest hooks run", Claude Code CHANGELOG 2.1.346"

## Related

[[do-not-rely-on-a-skill-or-command-hook-to-approve-actions-in-auto-mode]]
