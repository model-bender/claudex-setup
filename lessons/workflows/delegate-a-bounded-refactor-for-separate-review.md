---
id: delegate-a-bounded-refactor-for-separate-review
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://simonwillison.net/2026/Dec/27/hn-51072289/
---

# Delegate a bounded refactor for separate review

## TL;DR

Give an agent one concrete refactor as a separate task, including its callers, tests and docs.

## Why it matters

A small structural cleanup is easier to review when its changes are separate from the feature that prompted it.

## How to apply

Name the method and the intended change. Ask for all uses, tests and documentation to be updated in that task, then review the resulting diff on its own.

> "Now, telling an agent to "restructure that method into a new class, then update the tests and docs and all points that use it" is a prompt, it can run as a side quest and I can review the resulting work a few minutes later.", Simon Willison
