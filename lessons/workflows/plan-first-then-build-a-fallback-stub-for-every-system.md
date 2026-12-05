---
id: plan-first-then-build-a-fallback-stub-for-every-system
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-paid-claude-1-10-100-and-1-000-to-build-a-video-game_TqsT28sRag8_20261126.txt
---

# On a Big Autonomous Build, Spend the First Rounds Planning and Give Every System a Simple Fallback Version

## TL;DR

Split the product into separate systems, build a minimal working stub of each first, then deepen them, so one crashing system never stops the whole thing starting.

## Why it matters

In Nate Herk's budget test, Fable 5.2 with a team of about eight agents and a $1,000 cap chose on its own to spend its first three rounds (about $70) planning. It split the game into 13 separate systems and built a simple backup version of each, so that if any part ever crashed the game would still start. After those rounds the game was only a gray road and pink boxes. Round four then ran for over 3 hours, cost $312 and wrote about 22,000 lines of code; the finished game reached about 51,000 lines, roughly two and a half times the $100 tier's.

## How to apply

In the first round, ask the lead agent to list the independent systems (for example world, traffic, missions, audio) and write a minimal fallback for each that the app can run without the full version. Only then let later rounds replace stubs with full versions. Fable did this unprompted; putting it in the prompt, and requiring that the app still starts after every round, is this lesson's inference.

Checked: No mechanism claim. Figures (about eight agents, three planning rounds at about $70, 13 systems, a round four of over 3 hours, $312 and about 22,000 lines, about 51,000 lines at the end) are as reported in the video. Every tier got the same one-page brief, so the planning rounds were Fable's own choice.

## Related

[[insert-a-planning-phase-between-research-and-build-in-autonomous-prompts]]
