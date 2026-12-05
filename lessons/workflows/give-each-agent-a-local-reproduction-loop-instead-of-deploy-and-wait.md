---
id: give-each-agent-a-local-reproduction-loop-instead-of-deploy-and-wait
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - transcripts/ray-amjad/anthropic-s-rust-rewrite-is-a-masterclass-in-agentic-engineering_SfzT8cR8aek_20261129.txt
  - https://www.anthropic.com/research/migrating-api-to-rust
---

# Give the agent both codebases in its sandbox so it reproduces the bug locally before opening a PR

## TL;DR

When the only way to test a guess is PR, review, deploy and wait, move the check into the agent's sandbox: give it the old and new codebases and have it write its own test input that triggers the same difference.

## Why it matters

In Anthropic's Rust migration of the Messages API, every guess first needed a pull request, a review and a deployment before the agent could see whether the difference went away, so feedback took hours or days and agents often needed several tries. (The Anthropic post says the deploy was to a staging copy; the video describes it as production.) With both codebases and fast local checks in each agent's sandbox, a guess is tested in seconds, and only fixes that already reproduce and pass locally go to review.

## How to apply

Put both versions in the worker's sandbox. Have it form a hypothesis from the code around the divergence point (for example 'Rust orders JSON keys differently from Python'), write a request that reproduces the difference locally, fix, rerun the same request, and add a test that fails on the old code and passes on the new before opening the PR. A fix that passes locally can still fail on real traffic, because the agent only tested requests it wrote itself, so keep a later check on production.

Checked: No Claude Code or Codex mechanism named. The account was checked against the Anthropic post (https://www.anthropic.com/research/migrating-api-to-rust, fetched 2026-12-05): 'feedback was taking hours or days', 'Each agent ran in a cloud sandbox with both codebases', and 'agents could test a hypothesis in seconds, but only on requests they had written'.

