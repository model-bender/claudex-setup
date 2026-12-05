---
id: record-and-replay-the-nondeterministic-step-when-diffing-two-versions
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/ray-amjad/anthropic-s-rust-rewrite-is-a-masterclass-in-agentic-engineering_SfzT8cR8aek_20261129.txt
---

# Run the nondeterministic step once and replay its output when comparing two implementations

## TL;DR

When two versions are compared on the same input, call the nondeterministic dependency (here the model) once and replay its output into the second version, so every remaining difference is in your code.

## Why it matters

Claude does not say the same thing twice, so if both versions called the model the outputs would always differ and the customer would be billed twice.

## How to apply

In a differential test harness, capture the output of the nondeterministic call from the reference run and feed that recording to the candidate run instead of calling it again.

Checked: No mechanism named.

## Related

[[prove-a-trimmed-version-by-running-both-side-by-side]]
