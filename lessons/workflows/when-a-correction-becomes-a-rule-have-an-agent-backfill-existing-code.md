---
id: when-a-correction-becomes-a-rule-have-an-agent-backfill-existing-code
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - transcripts/ray-amjad/anthropic-s-rust-rewrite-is-a-masterclass-in-agentic-engineering_SfzT8cR8aek_20261129.txt
  - https://www.anthropic.com/research/migrating-api-to-rust
---

# When a review correction becomes a CLAUDE.md rule, have another agent sweep existing code for the same mistake

## TL;DR

A new CLAUDE.md rule only protects code written afterwards. Run an agent over the existing code to find and fix earlier violations, and back the rule with a regression test where possible.

## Why it matters

In Anthropic's Python to Rust rewrite of the Messages API (as Ray Amjad relays the article), engineer corrections from review went into CLAUDE.md as rules, but the same mistake could already sit in code written earlier. So when a rule was added, another agent went back to find where it also applied and fix those places, and where possible the rule was backed by a permanent check such as a regression test. The article gives an example: after an engineer made it a rule to port exactly what Python did, an agent compared the existing code with that rule and found seven more places where the port had relied on a guess.

## How to apply

After adding the rule, spawn an agent with the rule text: find every place in the codebase it applies and fix them. Where the rule can be tested, add a regression test that fails on the old pattern so the rule is enforced, not just written.

Checked: 2026-12-05, no mechanism claim. The Anthropic article "Migrating our Messages API to Rust" (anthropic.com/research/migrating-api-to-rust, curl) confirms the memory loop: an engineer's correction becomes a rule each new agent reads, a search for the same mistake, and a test; it is the source of the seven-places example.

## Related

[[fix-a-recurring-review-finding-at-its-source-not-per-pr]], [[turn-each-repeat-correction-into-a-failing-check-not-another-rule-line]]
