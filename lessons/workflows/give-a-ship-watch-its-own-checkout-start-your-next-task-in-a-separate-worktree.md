---
id: give-a-ship-watch-its-own-checkout-start-your-next-task-in-a-separate-worktree
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Give a /ship watch its own checkout: start your next task in a separate worktree

## TL;DR

The watch needs its branch left checked out, so the next task has to live in another worktree.

## Why it matters

Switching branches under a running watch breaks it, and the watch can edit and commit a file you are working on in the same checkout. It also runs on your machine and quota, so closing the laptop stops it.

## How to apply

Run /ship in the checkout that holds the PR branch, keep that session open and the machine awake, and start the next task in a new worktree. One session runs one watch; starting another ends the first.

Checked: Docs page ship-command: "Your uncommitted work: Claude can edit a file that you're working on, and can commit it." The worktree advice itself is the post's; the docs were not searched for the same sentence.

> "If you're just going to jump straight into your next task, then make sure to use a separate worktree for one of them.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[worktrees-for-parallel-independent-tasks]]
