---
id: after-codex-0-174-0-give-unattended-codex-exec-jobs-an-automatic-reviewer-or-they-decline
created: 2026-12-05
status: active
supersedes: null
category: automation
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.174.0
---

# After Codex 0.174.0, Give Unattended codex exec Jobs an Automatic Reviewer or They Decline Approval Requests

## TL;DR

`codex exec` no longer forces the approval policy to never; it uses your configured policy and reviewer, and when that reviewer is a human it warns on stderr and rejects the request because nobody can answer.

## Why it matters

A headless job that used to run every command under the forced `never` policy can now stop short on the first approval request, and a resumed or forked exec thread inherits whatever policy the source thread saved. The failure is a declined step inside a run that still exits, so it is easy to miss.

## How to apply

For scheduled or scripted `codex exec` runs, make the effective reviewer automatic (for example `--approve-for-me`, or a config whose `approvals_reviewer` is not the user) or set the policy explicitly on the command, and read stderr for the human-reviewer warning after the first run on 0.174.0.

Checked: `codex exec --help` on 0.174.0 lists `--approve-for-me` ("Route approval requests through automatic review using the workspace-write sandbox"); `approvals_reviewer` present in the native binary; the earlier forced `never` behaviour and the stderr warning read from PR openai/codex#63515 (merged 2026-11-24). No exec run was started.

> "`codex exec` honors configured approvals for new chats and inherits the saved policy and reviewer when resuming or forking. It warns when a human reviewer is required and declines requests that need interactive approval.", Codex CLI release notes 0.174.0

## Related

[[pick-the-codex-integration-layer-by-job-exec-sdk-app-server]]
