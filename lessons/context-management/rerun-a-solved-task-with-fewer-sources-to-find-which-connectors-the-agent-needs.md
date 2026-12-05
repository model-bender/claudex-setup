---
id: rerun-a-solved-task-with-fewer-sources-to-find-which-connectors-the-agent-needs
created: 2026-12-05
status: active
supersedes: null
category: context-management
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/production-monitoring-with-codex
---

# Rerun a Solved Task With Fewer Sources to Find Which Connectors the Agent Needs

## TL;DR

After a workflow succeeds, list the connectors it used, then repeat the same case with some removed to see which ones the conclusion depended on.

## Why it matters

The first working setup usually has more access than the task needs, and every extra source costs context and widens what the agent can reach. Removing sources against a case with a known answer shows the minimum set from evidence.

## How to apply

Record which connectors the agent called on a rehearsal, rerun the identical case with one or more disabled, and keep only the sources whose absence left the agent short of evidence.

Checked: No mechanism claim.

> "Try the same incident with fewer sources and note where Codex needs more evidence to reach a conclusion.", Anke Hao, Tony Loehr, Tony Alaniz (OpenAI developer blog)
