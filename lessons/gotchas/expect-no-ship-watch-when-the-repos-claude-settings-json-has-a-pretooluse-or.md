---
id: expect-no-ship-watch-when-the-repos-claude-settings-json-has-a-pretooluse-or
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Expect no /ship watch when the repo's .claude/settings.json has a PreToolUse or PermissionRequest hook on Bash, in bypassPermissions mode, or on native Windows

## TL;DR

/ship still opens and reviews the PR in these setups, but the follow-up watch never starts, and outside auto mode it waits at every prompt.

## Why it matters

A hook-heavy repo is exactly where you would expect unattended PR follow-up to work, and it silently degrades to a one-off review. The post also says the watch will not run in bypass-permissions mode and that on Windows the watch does not start.

## How to apply

Read the message /ship prints when the watch fails to start: it names the file and what to change. For unattended follow-up use auto mode in a WSL, macOS or Linux terminal session, and keep project-level Bash approval hooks out of the checkout you ship from (or accept review-only).

Checked: Docs page ship-command-troubleshooting, "A tool, rule, or hook blocks a watch": the watch "doesn't start where a project's hook could approve commands", example "a `PreToolUse` or `PermissionRequest` hook on shell commands in the checkout's `.claude/settings.json`". Docs page ship-command: "In `bypassPermissions` mode, no watch starts", "On native Windows, no watch starts", and no watch in a background session. The docs wording is narrower than the post (a hook that could approve commands), so a deny-only hook may be treated differently; not tested.

> "For example, you can't run a watch if you have a `PreToolUse` or `PermissionRequest` hook on Bash in the `.claude/settings.json` of your repo.", Addy Osmani (claude.dev blog, Claude Code team)
