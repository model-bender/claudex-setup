---
id: get-independent-opinions-from-identical-briefs-in-separate-threads
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/mark-kashef/8-ways-to-use-claude-and-gemini-4-neon-together_3tBcdC3UmSo_20261126.txt
---

# Get a clean second opinion by giving two models the same brief in separate threads

## TL;DR

Send two models the identical inputs in separate chats so neither sees the other's reasoning, then compare their conclusions. Agreement from models that think differently is stronger reassurance than one model's answer.

## Why it matters

Mark Kashef separates the threads so the models cannot see each other's thinking before they reach a final conclusion. His example pairs Opus with a Gemini model, which he describes as thinking and communicating very differently. His sample prompt asks each to quote the line that decided it; that this makes the two answers easier to compare is this lesson's inference.

## How to apply

Open two sessions (for example Claude Code on Opus and a second model). Paste the same meeting notes or interviews and the same constraint, such as 'We can only build these two features this month. Pick one and quote the exact line that decided it for you.' Do not share one session's output with the other until both have answered, then compare the picks and the quoted evidence.

Checked: 2026-12-05, no mechanism claim (a prompting workflow). Dedupe searches found cross-model review loops, debate panels and blind scoring, but no lesson on identical briefs kept apart until both have answered.

## Related

[[blind-the-labels-when-a-second-model-scores-two-builds]], [[give-each-side-of-a-model-comparison-its-own-worktree]]
