---
id: give-a-weekly-ci-tuning-routine-a-percentile-target
created: 2026-12-27
status: active
supersedes: null
category: automation
tool: claude-code
source_type: post
sources:
  - https://x.com/bcherny/status/2135821801209184764
---

# Give a weekly CI tuning routine a percentile target

## TL;DR

Give the agent a target for slow CI runs and the history it needs to measure progress each week.

## Why it matters

An average can improve while the slow runs that block contributors stay slow.

## How to apply

Name the workflow, duration target and percentile. Compare similar runs over time and require the agent to verify that each speedup preserves the checks.

> "optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly", Boris Cherny
