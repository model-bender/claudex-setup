---
id: run-a-ship-or-steward-watch-only-in-repos-where-you-trust-everyone-who-can-land-on-the-base
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Run a /ship or /steward watch only in repos where you trust everyone who can land on the base branch

## TL;DR

The watch merges the base branch into yours and runs your tests, so anyone who can land on the base branch can run commands on your machine.

## Why it matters

The test script runs under your credentials, and the merge and force-push blocks do not cover that path. If auto-merge is on, a fix from the watch can also be the thing that lets GitHub merge.

## How to apply

Use the local watch on your own or trusted team repos only. On open-source or mixed-trust repos, run /code-review and fix by hand, or leave the follow-up to the cloud PR Steward your admin sets up.

Checked: Docs page ship-command carries the same warning: "Run a watch only where you trust everyone who can merge to the base branch or push to your branch. Any of them can run programs on your computer with your credentials.".

> "Only run the watch locally on a repo where you trust everyone who can land changes on the base branch.", Addy Osmani (claude.dev blog, Claude Code team)
