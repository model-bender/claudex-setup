---
id: rehearse-an-agent-runbook-on-past-incidents-before-packaging-it-as-a-skill
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/production-monitoring-with-codex
---

# Rehearse an Agent Runbook on Past Incidents Before Packaging It as a Skill

## TL;DR

Run the investigation workflow against a few real past incidents as rehearsals, fix the instructions after each, and only then freeze it into a skill or plugin.

## Why it matters

A skill written from the runbook as imagined encodes steps nobody has watched the agent perform. Past incidents have a known root cause, so each rehearsal shows where the agent needed correcting before the workflow is trusted at 3 a.m.

## How to apply

Pick two or three resolved incidents, have the agent investigate each from the original alert, revise the instructions where a person had to step in, rerun, and capture the result as a skill once the rehearsals pass without correction.

Checked: No mechanism claim.

> "Once this process has been battle-tested a few times, it’s time to take a closer look at how to make this a repeatable workflow. Turning runbooks into skills is our recommended approach to codifying this otherwise tribal knowledge.", Anke Hao, Tony Loehr, Tony Alaniz (OpenAI developer blog)

## Related

[[turn-every-incident-and-revert-into-a-daily-eval-case-for-your-ai-reviewer]]
