---
id: add-an-explicit-pushback-rule-so-the-agent-weighs-a-challenge-on-its-merits-and-defends-work
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: [claude-code, codex]
source_type: canonical
sources:
  - https://developers.openai.com/api/docs/guides/latest-model
---

# Add an explicit pushback rule so the agent weighs a challenge on its merits and defends work that still holds

## TL;DR

OpenAI's GPT-6.3 guide offers this excerpt from the Codex system prompt as a starting point for tuning independent judgment: evaluate a challenge on its merits, then defend reasoning that still holds, investigate when unsure, or name and correct the specific mistake.

## Why it matters

The page's reason is that "A user’s suggestion may introduce new information or overlook something important", so the model needs "room to reconsider its recommendation and challenge assumptions that conflict with the available evidence."

## How to apply

If an agent gives way too readily when you push back, add the four sentences to your prompt or instruction file (AGENTS.md, CLAUDE.md). Then compare its behaviour on the same tasks before and after, as the guide advises for each prompt change. When you push back, check whether the reply defends, investigates, or names a specific mistake rather than simply agreeing.

Checked: No mechanism claim.

> "When the user challenges your work, evaluate the feedback on its merits. If your reasoning still holds, defend it. If you’re unsure, investigate further. If you were wrong, acknowledge the specific mistake and correct it.", OpenAI API docs, "Using GPT-6.3", Prompting best practices (excerpt from the Codex system prompt)
