---
id: let-claude-decide-when-to-delegate-instead-of-mandating-specialist-subagents
created: 2026-12-13
status: active
supersedes: null
category: agents
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-just-released-the-new-rules-of-how-to-prompt-it_QvQciQvf9Zo_20261209.txt
---

# Do not hard-wire specialist subagents into a skill; state the goal and let Claude decide when to delegate

## TL;DR

A skill that says always use these three specialist subagents can cost more than letting Claude handle the work itself or delegate to a generalist. Keep subagents for processes that truly need them and let Claude choose otherwise.

## Why it matters

Nate Herk, summarising an Anthropic harness anti-patterns post, reports that a single agent using skills to manage its context often outperformed a predefined team of specialist subagents, and that in the post's cost figure, telling Claude it must delegate to a specialist cost more than letting it delegate to a generalist or handle the work itself. His own run of the post's prompt-audit skill flagged three skills that always split work across subagents instead of letting Claude decide.

## How to apply

Audit skills for lines that force delegation (use subagent A for X, B for Y). Replace them with the goal and completion criteria, and keep named subagents only where a very specific process needs them. This lesson's inference: compare cost and output on a couple of runs before and after.

Checked: No settings key or flag is claimed. The cost figures come from a blog post the transcript reads aloud and were not re-verified against the original post.

## Related

[[thin-persona-subagent-file-routing-to-a-knowledge-folder]]
