---
id: move-must-run-checks-into-ci-and-branch-rules-before-using-a-ship-or-steward-watch-since-its
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Move must-run checks into CI and branch rules before using a /ship or /steward watch, since its commits and pushes skip git hooks

## TL;DR

A commit-msg, pre-commit or pre-push hook does not run on the commits and pushes Claude makes during a PR watch.

## Why it matters

Anything you enforce only through a git hook (message cleanup, lint, secret scan, push guards) silently stops applying to the watch's fixes. A hook that is correctly wired but not run looks the same as a hook with nothing to object to.

## How to apply

List what your git hooks enforce and mirror each must-have as a CI check or a branch rule before leaving a watch unattended. Tool hooks such as PreToolUse also do not apply to the gh and git commands Claude Code runs itself during those turns.

Checked: Docs page ship-command, table under the watch limits: "Git hooks in the repository's hooks folder | They run | They don't run for Claude's fetches, merges, commits, and pushes on those turns", and "Auto mode's check, and tool hooks such as `PreToolUse` ... don't apply to the `gh` and `git` commands that Claude Code runs itself". Not tested live. Whether a global core.hooksPath is skipped the same way is not stated in either source.

> "Furthermore, the commits and pushes made by Claude during the watch are not affected by git hooks in your repo, so make sure any checks that need to be present are added to CI and branch rules.", Addy Osmani (claude.dev blog, Claude Code team)
