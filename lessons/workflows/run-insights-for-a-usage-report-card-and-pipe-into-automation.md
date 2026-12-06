---
id: run-insights-for-a-usage-report-card-and-pipe-into-automation
created: 2026-07-10
status: active
supersedes: null
category: workflows
sources:
  - transcripts/mark-kashef/you-re-ignoring-the-two-best-features-in-claude-code_xssGpNx3its_20260704.txt
---

# Run /insights for a Usage Report Card on Your Recent Sessions, Then Pipe Its Recommendations Into Rules and Automation

## TL;DR

/insights reads the session transcripts still on disk (kept for `cleanupPeriodDays`, 30 days by default) and generates an HTML report card - what you work on, where you fail (wrong-diagnosis loops, over-broad actions), quick wins, hook suggestions, and an 'on the horizon' section with ready-to-paste meta-prompts - which you then feed straight back into .claude/rules and a scheduled skill to compound self-improvement.

## Why it matters

It turns your own transcript history into targeted, actionable feedback only Claude Code could know (top tools, failure patterns, features you are not using), and because it emits ready-to-run prompts and rule snippets you can close the loop automatically instead of just reading a dashboard. Distinct from /stats (cost) and /team onboarding (for teammates) - this grades and improves your own usage.

## How to apply

Update to a version that has it, run /insights, and scrub client data before opening the HTML. It also runs headless (`claude -p "/insights"`), which makes it easy to schedule.

Corrected 2026-12-06 against the docs page costs.md and the Claude Code 2.1.337 binary: the window is whatever sessions are still on disk, not a fixed 30 days (a run on 2026-12-06 covered 2026-10-29 to 2026-12-06); each run analyses at most 50 sessions it has not seen before and skips very short ones; it writes `~/.claude/usage-data/report.html` plus a timestamped copy; and it uses your plan's usage (one model call per new session plus about eight for the report, on Opus by default). It is not available in cloud sessions. Then act on it: 'take the suggested rules from the /insights report and save them as new rules in my .claude folder', or build a skill that runs /insights, extracts the friction points, stores them (e.g. Obsidian via its CLI) and emails a summary via the Google Workspace CLI, and schedule it monthly with /loop or /schedule. Pair with /powerup (a built-in 10-lesson interactive ASCII tutorial) to get beginners to ~80% first.

## Related

[[powerup-built-in-interactive-tutorial-for-beginners]]
