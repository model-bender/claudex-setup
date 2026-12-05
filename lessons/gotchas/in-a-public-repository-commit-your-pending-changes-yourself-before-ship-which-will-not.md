---
id: in-a-public-repository-commit-your-pending-changes-yourself-before-ship-which-will-not
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# In a public repository, commit your pending changes yourself before /ship, which will not commit them

## TL;DR

On a public repo /ship does no committing, and an existing PR will not pick up your uncommitted work.

## Why it matters

The same command behaves differently by repo visibility, so a habit learned on a private repo ships an incomplete PR on a public one.

## How to apply

On public repos, commit first, then run /ship to push, open the PR, review and watch.

Checked: Docs page ship-command: "In some cases, such as a public repository or auto-merge turned on, it doesn't commit your changes.".

> "Also, if you are working in a public repository, the command will not commit any changes for you.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes]]
