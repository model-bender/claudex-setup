---
id: check-the-working-tree-holds-only-the-change-in-question-before-a-review-of-uncommitted-work
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Check the Working Tree Holds Only the Change in Question Before a Review of Uncommitted Work

## TL;DR

A review of staged and unstaged changes covers everything dirty in the checkout, so stash or commit unrelated edits first.

## Why it matters

The reviewer cannot tell the change you care about from the half-finished edit next to it. Findings then spread over both and the run costs more for a less useful answer.

## How to apply

Run `git status` before a working-tree review and clear anything that is not part of the change, or review a branch diff from a clean checkout instead.

Checked: The live Codex Security CLI reference confirms the scope: `--working-tree` is "Scan staged and unstaged changes against `--base`. The base defaults to `HEAD`." Not run.

> "Unrelated edits broaden the investigation and can make it harder to connect the findings to the question that prompted the review.", OpenAI developer blog
