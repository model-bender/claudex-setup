---
id: make-an-agent-review-state-what-it-reviewed-excluded-and-deferred
created: 2026-12-05
status: active
supersedes: null
category: prompting
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Make an Agent Review State What It Reviewed, Excluded and Deferred

## TL;DR

A review report needs a coverage section next to its findings: which surfaces were examined, which were left out, and what was put off.

## Why it matters

"No findings" from a review that read a third of the change looks the same as "no findings" from one that read all of it. Coverage is what lets a reader decide whether a clean result means anything.

## How to apply

Add to the review prompt or REVIEW.md a required closing section listing reviewed paths, exclusions with reasons and deferred work. The Codex Security CLI writes this as its own artifact, `coverage.json`, beside `findings.json`.

Checked: No mechanism claim for the general rule; `coverage.json` is named in the post's list of scan outputs ("identifies the reviewed surfaces, exclusions, deferred work, and completeness") and was not produced locally.

> "They should also identify what was reviewed, excluded, or deferred so teams can understand the investigation’s limits.", OpenAI developer blog

