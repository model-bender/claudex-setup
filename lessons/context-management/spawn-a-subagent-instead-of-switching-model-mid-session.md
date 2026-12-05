---
id: spawn-a-subagent-instead-of-switching-model-mid-session
created: 2026-08-22
status: active
supersedes: null
category: context-management
tool: claude-code
sources:
  - transcripts/sean-kochel/anthropic_LWx5jp7eoBE_20260820.txt
---

# Need a Different Model or Effort Level Mid-Session? Spawn a Subagent Instead of Switching

## TL;DR

Changing the model in a running session invalidates the cache and forces a full reread on the next message, and on most models so does changing the effort level, so delegate the differently-modelled step to a subagent and leave the main session's prefix intact. The effort half no longer applies on Fable 5.1 and later, Opus 5.5, Sonnet 5.5 and Haiku 5.5 with an API key or a Claude subscription, where an effort change keeps the cache.

## Why it matters

Each model has its own cache, and on most models so does each effort level, so touching either mid-conversation throws away the cache; at 100,000 tokens into a session that means the next message reprocesses the entire history, which costs real money on API billing and burns through subscription limits. The usual advice is to make model switches between sessions, which is correct but inconvenient when you are mid-task and only need a different level for one step. A subagent sidesteps the trade entirely: it runs in its own context at whatever model and effort you specify and returns only its result, so the parent session never changes its own prefix. It also composes with the reason you wanted the switch in the first place, since a cheaper model on a noisy step keeps the noise out of the main window too.

## How to apply

When you catch yourself reaching for the model picker mid-session, phrase it as a delegation instead, for example "kick off a Haiku subagent to check the current git status of our branch" or hand a heavier reasoning step to a subagent pinned at the higher level. Keep model changes for session boundaries, and effort changes too wherever they break the cache (older models, Amazon Bedrock, Google Cloud's Agent Platform, a Claude apps gateway). On Fable 5.1 and later, Opus 5.5, Sonnet 5.5 and Haiku 5.5 with an API key or a Claude subscription, change effort in place for the one turn instead; see [[per-message-effort-change-keeps-the-cache-on-fable-5-1]]. Reserve the subagent for steps whose output is a compact answer, since a subagent is a poor fit for large multi-file edits that need the full conversation's nuance.

Corrected in place on 2026-12-05: the lesson said an effort change always invalidates the cache, which the current docs contradict for the current models. The model half is unchanged.

Checked: Live docs https://code.claude.com/docs/en/prompt-caching.md (Switching models, Changing effort level) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed: 'Each model has its own cache. Switching with `/model` means the next request reads the entire conversation history with no cache hits, even though the content is identical.' and 'With an API key or a Claude subscription, changing effort keeps the cache on Fable 5.1 and later, Opus 5.5, Sonnet 5.5, and Haiku 5.5.' The same page confirms the subagent half: 'The parent's cache is unaffected.' Docs only: this is server and request behavior, so there was no single string to look up in the binary.
