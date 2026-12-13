---
id: before-building-a-claude-gap-filler-check-whether-rival-tools-already-built-it
created: 2026-12-13
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/simon-scrapes/pro-advice-every-claude-user-should-know-before-2027_I513fFJkXYY_20261213.txt
---

# Before building a missing feature around Claude Code, check whether Cursor or another provider already shipped it and hold out if so

## TL;DR

Providers tend to follow the same lines, so a feature rivals have built is likely coming to Claude's own apps; build only the smallest stopgap if you must, and spend infrastructure effort on what only you have (your process, examples, clients, data).

## Why it matters

Simon says he deleted three things in December that took about four months to build because Claude caught up and did the same jobs better. The builds he describes are a command-center dashboard for orchestrating sessions, a cron scheduler and planning frameworks, now matched by the desktop app's scheduled tasks and session UI and by models that plan better on their own. The cost he names is the time spent fixing them after every Claude update.

## How to apply

Ask whether Anthropic or OpenAI would build it for everyone, and whether another provider has similar. If yes, hold out; if you need it now, build the smallest version that gets you through until it ships. Either way, build as a thin wrapper: keep what is yours in files (skills, instructions, examples) and let Claude's own apps do the rest.

Checked: No mechanism claim; this lesson's inference that the indicator is a heuristic, not a rule.

