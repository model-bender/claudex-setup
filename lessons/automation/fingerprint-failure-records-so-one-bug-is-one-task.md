---
id: fingerprint-failure-records-so-one-bug-is-one-task
created: 2026-12-05
status: active
supersedes: null
category: automation
tool: claude-code
source_type: post
sources:
  - transcripts/ray-amjad/anthropic-s-rust-rewrite-is-a-masterclass-in-agentic-engineering_SfzT8cR8aek_20261129.txt
  - https://www.anthropic.com/research/migrating-api-to-rust
---

# Group failure records by a fingerprint so each underlying bug becomes one agent task

## TL;DR

Before handing failures to agents, group them by a fingerprint of the failure. The same bug tends to leave the same mark on every request it touches, so a huge pile of records collapses into a handful of bugs.

## Why it matters

In Anthropic's Python to Rust migration of the Messages API, one bug could generate hundreds or thousands of diff records by the video's account, and 'hundreds of thousands of nearly identical diff records' by the article's. Without grouping, agents would be pointed at the same bug many times over.

## How to apply

Derive a stable key from each failure record, group on it, and create one work item per distinct key. The video skips how Anthropic computed theirs; the article gives it: the step and the piece of the prompt where the two versions first differed, the position where the difference began, and the length difference between the two versions, with none of the request text. A script ran every 10 to 30 minutes, grouped the records, and alerted a coordinating agent only when a new kind of record appeared; the coordinator assigned one worker agent to own each new kind. The article also notes a limit: after a fix was turned down, the same bug kept producing records with new fingerprints (the missing text fell at other positions), and agents linked those to the known bug from a memory note. This lesson's inference: a positional key can split one bug into several, so keep a way to link new keys to a known bug.

Checked: No Claude Code mechanism named. The article at https://www.anthropic.com/research/migrating-api-to-rust (published 2026-11-25, fetched 2026-12-05) was read against the transcript: it confirms the fingerprint grouping, the 10 to 30 minute script and the coordinator, and supplies the fingerprint fields and record count the video leaves out.

