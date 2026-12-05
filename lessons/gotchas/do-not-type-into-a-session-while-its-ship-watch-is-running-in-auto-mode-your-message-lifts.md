---
id: do-not-type-into-a-session-while-its-ship-watch-is-running-in-auto-mode-your-message-lifts
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Do not type into a session while its /ship watch is running in auto mode: your message lifts the watch's limits for that turn

## TL;DR

The blocks on merging and force-pushing apply to unattended turns only; a turn that answers your message runs without them.

## Why it matters

A casual "how is it going?" in the watching session can be the turn in which Claude is allowed to merge.

## How to apply

Leave the watching session alone and ask side questions in another session, or stop the watch first with `/ship stop` or `/steward stop`.

Checked: Docs page ship-command: "In a terminal session, you type a message while Claude is idle | Claude Code's limits are off while Claude answers your message ... In auto mode, Claude may then be allowed to merge".

> "For example, the test script also runs under your credentials, and if you type a message during a turn, that will allow the constraints to be lifted for that turn.", Addy Osmani (claude.dev blog, Claude Code team)
