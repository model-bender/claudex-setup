---
id: backtest-simple-ci-checks-against-past-regressions
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://x.com/bcherny/status/2136639215517786301
---

# Backtest simple CI checks against past regressions

## TL;DR

Ask the agent which type or lint checks would have prevented your previous regressions.

## Why it matters

A history of known failures gives you a way to test a check instead of guessing whether it helps.

## How to apply

Give the agent failing and fixed revisions. Ask it to start with simple checks, show failures before each fix and measure how many past regressions the checks catch.

> "Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible.", Boris Cherny
