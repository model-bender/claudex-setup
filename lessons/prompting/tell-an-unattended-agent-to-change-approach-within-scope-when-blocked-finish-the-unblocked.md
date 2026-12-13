---
id: tell-an-unattended-agent-to-change-approach-within-scope-when-blocked-finish-the-unblocked
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: [claude-code, codex]
source_type: canonical
sources:
  - https://developers.openai.com/api/docs/guides/latest-model
---

# Tell an unattended agent to change approach within scope when blocked, finish the unblocked part, and ask before substituting a different result

## TL;DR

OpenAI's GPT-6.3 prompting guide says that for tasks that run without supervision you should define how to verify the result, give the model room to try different approaches, have it check with you before substituting a different result, and have it finish whatever a blocker does not touch. It backs this with an excerpt from the Codex system prompt about changing approach within the task scope.

## Why it matters

The guide names two points where an unsupervised run goes wrong: an obstacle that makes the agent stop or pause, and an agent substituting a different result for the one asked. It pairs "Ask it to check with the user before substituting a different result." with the Codex system-prompt line "change your approach within the task scope and continue unless the user's instructions, an applicable policy, or a genuine technical dependency independently requires that condition."

## How to apply

Add three lines to the brief or instruction file for unattended runs: how to verify the result, "if an approach hits an obstacle, try another within scope", and "never substitute a different result without asking; finish the rest and list what you could not complete and why".

Checked: No mechanism claim.

> "If a blocker affects only part of the task, have the model finish the rest and explain what it couldn’t complete and why.", OpenAI API docs, "Using GPT-6.3", Prompting best practices (excerpts from the Codex system prompt)

