---
id: give-the-agent-a-scientific-method-skill-before-costly-experiments-freeze-variables-change
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
source_type: post
sources:
  - https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html
---

# Give the Agent a Scientific-Method Skill Before Costly Experiments: Freeze Variables, Change One Thing per Run

## TL;DR

For experiment work with expensive runs (ML training, decision models), load a skill that makes the agent ground each hypothesis in an observation, freeze every variable and change one thing per run.

## Why it matters

Breunig found that an offhand remark, note or question meant for later made Claude silently update many variables on the next run, which then had to be discovered and rerun. He saw the same failure with GPT, GLM and abliterated models, so it is instruction following plus proactivity, not one vendor's guardrail.

## How to apply

Write a short skill with those four rules (hypothesis from an observation, an experiment that can prove or disprove it, frozen variables, one change per run) and invoke it at the start of any session where a rerun costs real money or hours. He notes autoresearch harnesses avoid the problem because their prompts already carry this methodology.

Checked: No flag or setting claimed. Skills are a standard Claude Code feature (2.1.337 installed). The skill's content is the author's own description; he did not publish the file.

> "I ended up writing a scientific method skill (ground hypotheses in observations, run experiments to prove/disprove, freeze variables and try one thing at a time), which largely fixed the silent editing issues.", Drew Breunig

