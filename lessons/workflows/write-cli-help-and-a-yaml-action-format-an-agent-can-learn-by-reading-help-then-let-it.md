---
id: write-cli-help-and-a-yaml-action-format-an-agent-can-learn-by-reading-help-then-let-it
created: 2026-12-20
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://simonwillison.net/2026/Dec/13/shot-scraper-video/
---

# Write CLI help and a YAML action format an agent can learn by reading --help, then let it script browser videos of its own work

## TL;DR

shot-scraper video takes a YAML file describing actions against a site and records a video while it runs them; the format is designed for agents to write after reading `shot-scraper video --help`.

## Why it matters

Simon Willison built it to help agents make videos of their work. This lesson's inference: a recorded walkthrough lets you check an agent's UI change without running it yourself.

## How to apply

Point the agent at `shot-scraper video --help`, have it write the YAML for the flow it changed, and run it to record the video. Attaching that video to the pull request is this lesson's inference.

Checked: No mechanism claim verified locally; `shot-scraper video` is the author's own tool, described in the post.

> "The format is designed to be easy for agents to write, after first reading the shot-scraper video --help output to learn the syntax.", Simon Willison

## Related

[[design-cli-help-for-agents]]
