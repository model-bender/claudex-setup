---
id: hook-the-claude-code-interrupt-event-to-learn-who-stopped-a-turn-and-clean-up
created: 2026-12-05
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Hook the Claude Code Interrupt event to learn who stopped a turn and clean up

## TL;DR

Claude Code now has an Interrupt hook event whose payload says whether a person, another session or the system stopped the turn.

## Why it matters

Cleanup or state capture on Esc no longer has to be guessed from Stop, and a hook can treat a human interrupt differently from a system one.

## How to apply

Register an `Interrupt` entry under hooks in settings.json to log partial progress or release locks, and branch on the stop origin in its payload (observe one real payload first).

Checked: `command grep -c -a -- '"Interrupt"'` on the 2.1.337 binary returned 6, so the event name exists in the binary; payload fields not verified.

> "Added an `Interrupt` hook event that fires when a turn is interrupted and says whether a person, another session or the system stopped it", Claude Code CHANGELOG 2.1.335

## Related

[[add-a-codex-interrupt-hook-to-capture-state-on-esc]]
