---
id: make-memory-recall-say-found-nothing-instead-of-guessing
created: 2026-12-05
status: active
supersedes: null
category: memory
tool: claude-code
sources:
  - transcripts/simon-scrapes/i-built-a-claude-system-that-makes-context-loss-impossible_t6azkOJwx5M_20261126.txt
---

# Make memory recall report 'found nothing' instead of guessing

## TL;DR

A recall tool should state plainly when the archive has no match. An explicit empty result is what lets you trust the positive answers.

## Why it matters

The speaker asks his system about a fourth pricing tier that was never decided and it reports finding nothing. He calls that just as important as the hit, because it is what lets you trust the answers it does give. (This lesson's inference: without it, a made-up answer looks the same as a recalled one.)

## How to apply

In the recall skill or tool, require a citation (file, line, date) for every answer and an explicit 'nothing found' when there is no hit. Test it the way the speaker does, by asking about something you know was never decided.

Checked: No Claude Code mechanism named. The behaviour is the speaker's own memory system in his demo; nothing built into Claude Code is claimed.

## Related

[[semantic-hybrid-memory-search-with-reranking]]
