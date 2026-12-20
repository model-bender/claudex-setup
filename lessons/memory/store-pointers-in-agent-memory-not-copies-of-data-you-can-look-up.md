---
id: store-pointers-in-agent-memory-not-copies-of-data-you-can-look-up
created: 2026-12-20
status: active
supersedes: null
category: memory
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/anthropic-s-new-rules-for-building-24-7-ai-agents_0GFJIq8QNbY_20261218.txt
---

# Save a pointer in agent memory for anything the agent can look up again, not a copy

## TL;DR

Memory should hold only what the agent cannot retrieve later. If the data lives in a CRM or wiki, store where it lives, and keep the main instruction file as a routing map to those places.

## Why it matters

Nate Herk relays Anthropic's playbook for always-on agents: every run starts fresh, so memory is what carries state, and it should only hold what the agent cannot look up again; anything that lives in a CRM, business wiki, finance records or YouTube data is saved as a pointer instead of a local copy. He also cites an experiment where an agent that wrote 413 memory files earned one badge while a stronger model that wrote nine files earned four, and notes the models differ, so more memory is not evidence of a better agent.

## How to apply

In the memory or CLAUDE.md instructions, add a rule that anything retrievable from a system of record (CRM, wiki, finance or analytics data) is saved as a pointer (where it lives and how to fetch it), never as a duplicated copy. Keep the top-level instruction file as a routing map: one line per area saying where that area's source of truth lives. Reserve memory files for what cannot be looked up: instructions, corrections learned about the user, a record of what was already reported, and per-task progress.

Checked: No settings key, flag or command claimed; this is a memory-content practice. The Anthropic playbook and the 413-file experiment are the creator's account and were not independently checked.

