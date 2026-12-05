---
id: give-an-incident-agent-its-own-read-only-service-account-in-each-monitoring-system-and-widen
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/production-monitoring-with-codex
---

# Give an Incident Agent Its Own Read-Only Service Account in Each Monitoring System and Widen Scope Only on Need

## TL;DR

Connect an on-call agent to logs, traces, runtime state and deploy history through dedicated read-only service accounts, starting narrow.

## Why it matters

An agent investigating production with a person's credentials can do whatever that person can. A per-system service account makes the limit a property of the credential and can be widened or revoked without touching anyone's own access.

## How to apply

Create one service account per observability system for the agent, grant read on the smallest useful slice, name those sources and where they are in the instructions, and add scope only when an investigation shows it lacked evidence.

Checked: No mechanism claim (the post's next sentence: "you can create service accounts in those systems to maintain granular control over the resources Codex can access").

> "Keeping in mind the principles of progressive disclosure, the access to these sources should typically be read-only, and it’s better to start with a smaller scope and broaden access once there’s a need for more information.", Anke Hao, Tony Loehr, Tony Alaniz (OpenAI developer blog)

