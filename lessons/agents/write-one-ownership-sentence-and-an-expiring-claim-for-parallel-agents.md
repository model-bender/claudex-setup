---
id: write-one-ownership-sentence-and-an-expiring-claim-for-parallel-agents
created: 2026-12-20
status: active
supersedes: null
category: agents
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/anthropic-s-new-rules-for-building-24-7-ai-agents_0GFJIq8QNbY_20261218.txt
---

# Give parallel agents one sentence saying who owns which request, plus a claim that expires

## TL;DR

When several agents or sessions can see the same work, add one line to each agent's instructions naming who owns which kind of request, and make a claim lapse if its holder goes quiet.

## Why it matters

Per Nate Herk's summary of an Anthropic experiment, eight assistants reading the same Slack channel did a one-shot irreversible request twice or more 69% of the time, even though each acted sensibly. One sentence of ownership per assistant fixed the duplicates, but when the owner went offline almost no requests were done, so a claim that expires and can be picked up by another assistant was the version that held up. He saw the same failure himself when several Claude Code chats in one folder had one chat build another's deliverable.

## How to apply

Put a line in each agent's instructions (or each session's CLAUDE.md) stating which kind of request it owns and which it must leave alone. For work that must happen exactly once, have the agent record a claim with an expiry, and tell the other agents to take the job over if the claim lapses without a result. Treat the percentages as the creator's report of the experiment; this lesson's inference is that the same rule applies to several Claude Code sessions sharing a folder.

Checked: No settings key, flag or command claimed. The experiment figures come from the creator's retelling of an Anthropic article and were not verified at the source.

## Related

[[agent-teams-agent-should-not-touch-same-files]]
