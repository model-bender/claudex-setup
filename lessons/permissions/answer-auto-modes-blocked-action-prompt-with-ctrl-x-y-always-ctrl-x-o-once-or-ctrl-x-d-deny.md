---
id: answer-auto-modes-blocked-action-prompt-with-ctrl-x-y-always-ctrl-x-o-once-or-ctrl-x-d-deny
created: 2026-12-20
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Answer auto mode's blocked-action prompt with ctrl+x y (always), ctrl+x o (once) or ctrl+x d (deny)

## TL;DR

Since 2.1.347, when Claude stops after auto mode blocked one of its actions, a prompt offers to allow it: ctrl+x y always allows the command, ctrl+x o allows it once, and since 2.1.353 ctrl+x d denies it and moves to the next prompt.

## Why it matters

The chords decide a blocked action in place. ctrl+x y always allows the command, so keep it for commands you would put in an allow rule anyway.

## How to apply

When the prompt appears after a block, press ctrl+x o for a one-off, ctrl+x y only for a command you would put in an allow rule anyway, and ctrl+x d to refuse and go on.

Checked: The chords are terminal UI bindings named in the 2.1.347 and 2.1.353 changelog entries; not exercised in this run.

> "Added a prompt to allow an action that auto mode blocked, shown when Claude stops without it. For a command in the terminal, press `ctrl+x y` to always allow it or `ctrl+x o` to allow it once", Claude Code CHANGELOG 2.1.347

## Related

[[auto-mode-pauses-after-repeated-blocks-headless-runs-skip-the-action]]
