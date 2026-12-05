---
id: per-message-effort-change-keeps-the-cache-on-fable-5-1
created: 2026-09-12
status: active
supersedes: null
category: model-selection
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/how-anthropic-actually-prompts-fable-5-1_FBVNS1l5Vb8_20260910.txt
---

# On Fable 5.1 and the Current Models, Change Effort Per Message and Keep the Prompt Cache

## TL;DR

Fable 5.1 supports a per-message effort change that preserves the prompt cache, and in Claude Code so do later Fable models, Opus 5.5, Sonnet 5.5 and Haiku 5.5 when you sign in with an API key or a Claude subscription. On most other models, and on Amazon Bedrock, Google Cloud's Agent Platform or a Claude apps gateway, running later turns at a different effort invalidates it.

## Why it matters

The standing rule is to never touch the model or effort dial mid-session, because both live in the cached prefix and changing either reprocesses the whole history uncached, which is why the usual workaround is to delegate the odd step to a subagent. Fable 5.1 relaxed that for effort specifically, and the current models follow it, so one genuinely hard turn inside an otherwise cheap conversation no longer costs a full re-cache. The model half of the rule still stands.

Corrected in place on 2026-12-05: the lesson said an effort change keeps the cache only on Fable 5.1 and breaks it on other models. The current docs list Opus 5.5, Sonnet 5.5, Haiku 5.5 and later Fable models as keeping it too (the id keeps its old name so existing links still resolve).

## How to apply

On Fable 5.1 or later, Opus 5.5, Sonnet 5.5 or Haiku 5.5, with an API key or a Claude subscription, raise effort for the single turn that needs it and drop it back afterwards, rather than pinning the session high or spinning up a subagent. Claude Code applies the new level there without asking; where the change would break a warm cache, it asks you to confirm first, which tells you which case you are in. On older models, on Amazon Bedrock, Google Cloud's Agent Platform or a Claude apps gateway, with `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` set, or under a HIPAA configuration, keep effort changes at session boundaries or delegate the step.

Checked: Live docs https://code.claude.com/docs/en/prompt-caching.md (Changing effort level) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed: 'With an API key or a Claude subscription, changing effort keeps the cache on Fable 5.1 and later, Opus 5.5, Sonnet 5.5, and Haiku 5.5. Claude Code applies the new level without asking.' and 'Before v2.1.260, changing effort on Fable 5.1 with an API key or a Claude subscription also invalidated the cache.' Docs only: this is server and request behavior, so there was no single string to look up in the binary.

## Related

[[spawn-a-subagent-instead-of-switching-model-mid-session]], [[prompt-cache-what-breaks-it]], [[max-effort-is-a-trap-quality-plateaus-at-high]]
