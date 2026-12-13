---
id: keep-the-skill-in-main-send-only-its-heavy-step-to-a-subagent
created: 2026-12-13
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/simon-scrapes/they-re-lying-to-you-about-ai-agents-here-s-what-claude-actually-said_bE-s1DQzh1E_20261209.txt
---

# Keep a skill in the main session and hand only its heavy step to a subagent

## TL;DR

Let an orchestrator skill do the thinking in the main session and delegate the step that loads heavy references or runs scripts. Either give the subagent a skills field or set context: fork on that skill.

## Why it matters

Simon Scrapes does this in his Instagram carousel setup: the main session only needs to know which images go in, not how they were made, so the style references and scripts stay out of its context.

## How to apply

Option one: in the subagent's frontmatter set skills: to preload the skill, so the worker already knows the process. Option two: set context: fork in the skill's own frontmatter so the whole skill runs in a clean context. Both start without your conversation history.

Checked: Claude Code docs sub-agents page (fetched 2026-12-13): skills frontmatter field preloads full skill content into the subagent; context: fork runs a skill in a subagent; neither sees conversation history. Binary 2.1.346 contains context: fork (1 hit).

