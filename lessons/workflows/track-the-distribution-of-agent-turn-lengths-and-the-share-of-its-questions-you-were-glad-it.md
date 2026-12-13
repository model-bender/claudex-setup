---
id: track-the-distribution-of-agent-turn-lengths-and-the-share-of-its-questions-you-were-glad-it
created: 2026-12-13
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
source_type: post
sources:
  - https://newsletter.kentbeck.com/p/human-need-flow
---

# Track the distribution of agent turn lengths and the share of its questions you were glad it asked, not the average

## TL;DR

Beck lists turn-length variance and question quality (the share of the agent's questions you are satisfied it asked) among the numbers to track when working with an agent. Long "this is taking a long time" turns cost human attention, and asking dumber questions is not an allowed way to make turns shorter.

## Why it matters

Averages hide the "this is taking a long time" turns that lose a human's train of thought, and shortening turns by asking trivial questions defeats the purpose.

## How to apply

Collect stats on your own agent use. Log turn durations and look at their distribution, not the average, and sample the agent's questions for the share you were satisfied it asked. Track these as baselines, not targets (Beck cites Goodhart). To experiment, Beck suggests telling the agent: "Never take a turn longer than X. If you exceed X, stop, discard any partial work, and ask me for help."

Checked: No mechanism claim.

> "Don’t tell me about average turn length! Not without telling me about the distribution of turn lengths, anyway.", Kent Beck

## Related

[[batch-alignment-questions-instead-of-round-by-round]], [[as-an-experiment-cap-agent-turn-length-and-have-it-stop-and-ask-for-help-past-the-cap]]
