---
id: paste-a-catalogue-of-llm-ui-tells-into-the-agent-as-an-audit-pass-over-its-own-ui-output
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: claude-code
source_type: post
sources:
  - https://simonwillison.net/2026/Dec/7/llm-ui-smells/
---

# Paste a catalogue of LLM UI tells into the agent as an audit pass over its own UI output

## TL;DR

After Claude builds a UI, paste a written catalogue of LLM UI tells (Taylor Finley's gist is built for this) into the agent and have it run an audit pass over the project to spot tells still in place.

## Why it matters

Claude repeats recognisable UI habits (monospace eyebrows, fingernail cards, context-leaking copy like "All files processed locally in your browser"); a named checklist lets the agent catch them.

## How to apply

Keep the catalogue (Taylor Finley's gist, or your own list of tells) where you can paste it. After an agent builds or changes a UI, paste it in and ask for an audit pass that names each tell it finds in the project, then decide which to stamp out.

Checked: No mechanism claim.

> "The Gist is designed to be pasted into an agent to have it run an audit pass. I tried it on one of my own projects and it spotted something I hadn't yet stamped out.", Simon Willison (linking Taylor Finley's gist)
