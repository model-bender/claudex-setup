---
id: avoid-rerunning-unchanged-passing-tests-for-routine-edits
created: 2026-12-27
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-just-revealed-how-they-actually-use-opus-5-6_4dgCIiKzS8Q_20261222.txt
---

# Avoid rerunning unchanged passing tests for routine edits

## TL;DR

For routine work, ask Claude to test the affected area once unless the change warrants further verification.

## Why it matters

Herk recommends avoiding repeated checks on quick edits. This targets redundant invocations, not the requirement to show that the work passes.

## How to apply

In project instructions, ask for checks on what changed and no repeats of an unchanged passing check without a reason. Leave room for deeper checks when the stakes warrant them.
