---
id: give-a-self-check-loop-a-three-attempt-failsafe-that-stops-and-reports
created: 2026-12-20
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/simon-scrapes/the-7-levels-of-claude-and-how-to-level-up_Bv1fmIknjTU_20261218.txt
---

# Give a checklist-gated skill a failsafe: after three failed passes, stop and tell the user

## TL;DR

When a skill makes Claude fix failing checklist boxes before handing back, add a cap of three attempts, after which it stops and reports instead of looping.

## Why it matters

A checklist gate without a cap can keep fixing the same failing item forever. Simon Scrapes adds the stop so the run ends with a message when a box still fails.

## How to apply

In the skill, after the checklist, add: do not hand back until every box is ticked with evidence; if an item still fails after three attempts, stop and tell the user which item failed and why.

Checked: No mechanism claim; a prompt-level instruction written into a skill.

