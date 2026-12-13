---
id: on-small-jobs-let-opus-work-alone-subagent-briefing-overhead-can-cost-more-than-the-cheaper
created: 2026-12-13
status: active
supersedes: null
category: model-selection
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1yhoq1q/does_delegating_from_opus_to_cheaper_models/
---

# On small jobs let Opus work alone: subagent briefing overhead can cost more than the cheaper tokens save

## TL;DR

About 500 benchmarks on real open-source repos: on three small tasks Opus wrote a short script and answered from its output, which was cheaper than briefing any subagent, and left alone it rarely delegates.

## Why it matters

Each subagent starts from scratch and Opus reuses its own cached context, so the delegation overhead can outweigh the cheaper model's price on small tasks.

## How to apply

Reserve Haiku or Sonnet subagents for wide, read-heavy work; for a small change keep Opus in the main session and tell it to use a script rather than file-by-file reads.

Checked: No mechanism claim (a benchmark report by one author with a GitHub repo, not independently reproduced).

> "On small jobs, Opus alone can be cheaper and better than Opus + subagents", u/BeginningSir7334 on r/ClaudeCode

## Related

[[tell-opus-to-fan-read-heavy-reviews-out-to-haiku-subagents-it-never-delegates-alone]]
