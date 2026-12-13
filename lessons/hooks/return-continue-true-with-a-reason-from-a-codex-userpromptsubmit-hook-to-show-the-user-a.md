---
id: return-continue-true-with-a-reason-from-a-codex-userpromptsubmit-hook-to-show-the-user-a
created: 2026-12-13
status: active
supersedes: null
category: hooks
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/pull/65814
---

# Return "continue": true with a reason from a Codex UserPromptSubmit hook to show the user a note without blocking the prompt or telling the model

## TL;DR

Since Codex 0.176.0 a UserPromptSubmit hook has two separate channels on an allowed prompt: `reason` (with an explicit `"continue": true`) is shown to the user only, and `additionalContext` goes to the model.

## Why it matters

Before this a hook could only explain itself when it blocked; a reminder or audit note on an allowed prompt had to be pushed into model context or dropped. A `"decision": "block"` still wins even with `"continue": true`, so a gate hook cannot be weakened by this field by accident.

## How to apply

In a Codex UserPromptSubmit hook, emit `{"continue": true, "reason": "<note for the user>"}` for user-facing notices, and put anything the model should act on in `additionalContext`; leave `continue` explicit, since an omitted `continue` does not surface the reason.

Checked: PR #65814 merged 2026-12-05 and listed in the rust-v0.176.0 release (published 2026-12-10); `hooks stable true` in `codex features list` on Windows 0.177.1. Not exercised: firing the hook needs a live session (a model call), so observe one real payload before relying on it.

> "A hook that explicitly returns `\"continue\": true` with a nonblank `reason` now reports that reason as a hook message. The reason stays out of model requests, and `additionalContext` still reaches the model.", openai/codex PR #65814 (shipped in rust-v0.176.0)
