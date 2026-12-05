---
id: schedule-a-sync-external-data-skill-to-run-daily-in-the-claude-desktop-app
created: 2026-12-05
status: active
supersedes: null
category: automation
tool: claude-code
sources:
  - transcripts/austin-marchese/7-claude-skills-but-they-get-increasingly-more-powerful_qUApfGl0Xgk_20261130.txt
---

# Schedule a sync skill in the Claude desktop app to pull fresh context every day

## TL;DR

Build a skill that pulls new data from your connected sources into your context store, then put it on a daily schedule in the Claude desktop app (the speaker runs it at 8:00 a.m.).

## Why it matters

Context only stays useful with a steady inflow (the speaker pictures it as a lake that stays full only with water flowing in). The sync targets dynamic context such as emails, calls and messages, which goes stale, and leaves static context alone. With it scheduled, the speaker says the system knows recent activity without the user doing anything.

## How to apply

Three steps from the transcript: establish the connections (list where your data is created), create the skill, schedule it. The transcript says only that the schedule is set directly in the Claude desktop app and does not name the screen. From the docs check, there are two places: in the Code tab, click Scheduled in the sidebar (Routines in apps that still show the earlier name), start a new task whose instructions run the skill, and pick the Daily schedule with a time; or create a scheduled task in Claude Cowork.

Checked: Live docs code.claude.com/docs/en/desktop-scheduled-tasks.md (fetched 2026-12-05): the Code tab has a Scheduled tasks page with a Daily option; local scheduled tasks need Claude Desktop 1.1.5368 or later. Not in the transcript but in the docs: a local task only fires while the app is open and the computer is awake (a missed daily run gets one catch-up run on wake), and a cloud task runs with the machine off but works from a fresh clone with no local file access. Support article support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork (fetched 2026-12-05): Cowork scheduled tasks are on paid plans, can use connectors and skills, run remotely even when the computer is asleep, and work with connectors and the files saved to the Claude account, so a sync that writes to a local folder belongs in a local Code tab task. The 8:00 a.m. time is the speaker's own setting.

## Related

[[loop-command-for-recurring-in-session-tasks]]
