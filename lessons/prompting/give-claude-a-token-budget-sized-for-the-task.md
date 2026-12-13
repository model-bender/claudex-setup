---
id: give-claude-a-token-budget-sized-for-the-task
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-just-released-the-new-rules-of-how-to-prompt-it_QvQciQvf9Zo_20261209.txt
---

# If you give Claude a token budget, size it to the task: too small and it stops before the work is done

## TL;DR

A stated token budget makes Claude plan efficiently, but one that is too small makes it stop early. In the cited test a 6,000 token budget for 12 tickets resolved only 41 percent, while resolving all of them took about 40k tokens.

## Why it matters

Nate Herk reads from an Anthropic post that a fixed token budget can limit Claude's work output and that a budget right for one model may be too small for another. He had never tried budgets before and plans to.

## How to apply

When you cap tokens in a prompt or harness, make the cap big enough for the whole task on the model in use, and re-check it when you switch models, since a budget sized for one model may be too small for another. This lesson's inference: estimate the full-task cost by running once uncapped before setting the cap, and treat the budget as a prompt-level instruction, since the transcript names no Claude Code setting for it.

Checked: No mechanism claim (no flag or setting named). The figures are relayed from a blog post and were not re-verified.
