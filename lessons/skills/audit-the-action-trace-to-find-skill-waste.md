---
id: audit-the-action-trace-to-find-skill-waste
created: 2026-12-27
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/stop-building-claude-skills-run-skill-loops-instead_79WJ0YNDY6E_20261224.txt
---

# Audit a skill's action trace before rewriting its instructions

## TL;DR

Inspect a baseline run action by action and target work that did not improve the result.

## Why it matters

Herk distinguishes rendering time from model work. The loop found repeated searches and code being recreated.

## How to apply

Have Claude Code name the waste in one completed run and propose changes tied to specific actions rather than simply shortening the skill.
