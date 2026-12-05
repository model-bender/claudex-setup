---
id: set-claude-code-goal-checkin-minutes-to-tune-or-disable-goal-check-ins
created: 2026-12-05
status: active
supersedes: null
category: settings
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/unfortunately-never-hitting-your-claude-limit-is-too-easy_H2nWsau3ItE_20261202.txt
---

# Set CLAUDE_CODE_GOAL_CHECKIN_MINUTES to change or turn off /goal check-ins

## TL;DR

The interval at which /goal checks in on its own is configurable, and 0 turns the check-ins off.

## Why it matters

Each idle check-in is a turn Claude Code starts on its own, and a turn sends the full context, so on a large conversation it costs usage with nobody watching. The transcript only says the time can be changed to zero and to ask Claude Code how. From the docs check, the cost is bounded: a check-in comes due only while background work has kept the goal waiting, and Claude Code starts at most three idle check-ins per goal between your prompts (v2.1.246 or later).

## How to apply

Export CLAUDE_CODE_GOAL_CHECKIN_MINUTES=<minutes> (whole minutes, at most 10080; the default first interval is 30 and later ones back off), or set it to 0. Per the docs, 0 also turns off the goal's automatic retries after errors, so use it knowingly.

Checked: Transcript names no variable; confirmed CLAUDE_CODE_GOAL_CHECKIN_MINUTES in Claude Code 2.1.337 binary (0 disables the check-in timer) and in live docs at code.claude.com (fetched 2026-12-05) goal page: 'Set it to 0 to turn off check-ins and automatic retries.' Check-ins require v2.1.234 or later, idle check-ins v2.1.236 or later; the env-vars page gives the default of 30 and the 10080 ceiling.

## Related

[[background-loops-and-schedules-resend-the-whole-chat-each-time-they-fire]]
