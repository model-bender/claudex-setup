---
id: diagnose-agent-failures-as-gather-act-or-verify
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/simon-scrapes/unfortunately-claude-code-really-is-this-simple-ignore-opus-5-6_s7VmuWUpl-M_20261223.txt
---

# Diagnose which part of the agent loop failed

## TL;DR

Before changing the setup, distinguish missing facts, a wrong action despite correct facts and a bad result the agent failed to catch.

## Why it matters

In a hypothetical pricing example from Scrapes, an agent edits an old file. Checking the live price reveals that it has not changed.

## How to apply

Ask what the agent knew, what it did and how it checked the result. Fix the context, the action or the verification step that failed before automating the same task.
