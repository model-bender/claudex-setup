---
id: run-git-status-before-ship-because-it-commits-every-pending-change-as-if-you-ran-git-add-a
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Run git status before /ship, because it commits every pending change as if you ran git add -A

## TL;DR

/ship stages and commits everything uncommitted in the checkout, new files included, so look at git status first.

## Why it matters

Scratch files, half-finished edits and stray notes ride into the pull request unless you remove or stash them first. It respects .gitignore and looks for secrets by file name only.

## How to apply

Before /ship, run git status, delete or `git stash push -u -- <file>` anything that should not be in the PR, then run /ship. You can abort with Esc when it announces the commit.

Checked: Docs page ship-command confirms: "`/ship` can commit all your uncommitted changes, new files included. In your shell, run `git status`", and that secrets are matched by file name only. `/ship` (75 lines) and `git add -A` (11 lines) present in the 2.1.337 binary.

> "The first step, where `/ship` commits your pending changes as if you had run `git add -A`, sometimes catches people by surprise, so be sure to run `git status` before running `/ship`.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes]]
