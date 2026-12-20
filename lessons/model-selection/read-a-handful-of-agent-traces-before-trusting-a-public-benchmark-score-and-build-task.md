---
id: read-a-handful-of-agent-traces-before-trusting-a-public-benchmark-score-and-build-task
created: 2026-12-20
status: active
supersedes: null
category: model-selection
tool: claude-code
source_type: post
sources:
  - https://hamel.dev/blog/posts/benchmarks/
---

# Read a handful of agent traces before trusting a public benchmark score, and build task-specific evals instead

## TL;DR

Before trusting a public benchmark score, spend an hour reading a handful of its traces; the post expects that to lead you to build task-specific product evals.

## Why it matters

The post audits popular agent benchmarks and finds grader bugs, impossible tasks, agents reading answer keys and averages that hide variance, so a headline score can mislead a model choice.

## How to apply

When a benchmark is near saturation read the failures first, prioritise high-variance tasks and turn/time outliers, and check for graders enforcing rules the prompt never states. Then replace the score with evals on your own tasks.

Checked: No mechanism claim.

> "At a minimum, we recommend spending an hour reading a handful of traces before trusting a benchmark", Hamel Husain and Antaripa Saha

## Related

[[check-the-sample-size-before-rerouting-to-a-hyped-model]]
