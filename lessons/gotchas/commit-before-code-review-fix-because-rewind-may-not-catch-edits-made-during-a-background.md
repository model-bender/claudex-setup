---
id: commit-before-code-review-fix-because-rewind-may-not-catch-edits-made-during-a-background
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Commit before /code-review --fix, because /rewind may not catch edits made during a background review

## TL;DR

The --fix edits from a background review can sit outside the checkpoint /rewind restores, so git is the reliable undo.

## Why it matters

/rewind is the usual safety net for unwanted edits, and here it can miss them without saying so.

## How to apply

Commit (or stash) your work before `/code-review --fix`, then use git diff and git restore to drop fixes you do not want.

Checked: `/code-review` with `--fix` and `--comment` is a listed skill in this 2.1.337 session; the /rewind gap itself was read in the post only and not reproduced.

> "Edits made by `--fix` during a background review may not be caught by `/rewind`. Commit first if you want an easy way back.", Addy Osmani (claude.dev blog, Claude Code team)

