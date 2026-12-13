---
id: do-not-rely-on-autocompactwindow-as-a-hard-cap-one-long-agentic-turn-can-run-far-past-it
created: 2026-12-13
status: active
supersedes: null
category: context-management
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1ybqmu2/i_halved_claude_codes_autocompact_window_for_a/
---

# Do not rely on autoCompactWindow as a hard cap: one long agentic turn can run far past it

## TL;DR

In a month-long field report, halving autoCompactWindow from 600K to 300K moved average context only 5 to 13 percent, raised compactions 1.4 to 2.2 times, and a 300K window still peaked at 774K.

## Why it matters

A lower window looks like a cost cap but compaction only fires between turns, so it mostly adds summary passes and cache rebuilds without bounding the worst sessions.

## How to apply

Do not tune autoCompactWindow expecting a ceiling on context or cost; keep it near the 400K default and hand off or /clear deliberately before a long agentic turn.

Checked: AutoCompactWindow present in the 2.1.346 binary (command grep -c -a = 5); nothing in the binary or docs checked for the "between turns" behaviour, so this is a single user's measurement (not a controlled trial, as the post says).

> "Compaction seems to happen between turns, so one long agentic turn can blow straight through it.", u/NextSoftware8102 on r/ClaudeCode

## Related

[[set-a-fixed-token-auto-compact-window]]
