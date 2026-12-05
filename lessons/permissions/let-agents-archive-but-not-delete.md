---
id: let-agents-archive-but-not-delete
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: [claude-code, codex]
sources:
  - transcripts/nate-herk-ai-automation/spacex-engineer-explains-the-new-rules-of-building-with-ai_M7DZS0WnrGA_20261205.txt
---

# Give agents an archive action and withhold delete

## TL;DR

Where an agent needs to clear things away, let it archive and do not give it the ability to delete.

## Why it matters

Archiving is a two-way door and deleting is a one-way door, so the same cleanup job becomes recoverable. The speaker gives it as his own team's practice ('we have agents who can archive things but not actually delete things') when listing the one-way doors (sending, deleting, paying, publishing) that should always get a human look or a hard block.

## How to apply

The video gives no implementation. This lesson's inference: expose an archive tool or move-to-archive step to the agent and block the delete operation in its permissions or tool list.

Checked: No mechanism named.

## Related

[[deny-list-test-if-claude-gets-this-wrong-once-can-i-take-it-back]]
