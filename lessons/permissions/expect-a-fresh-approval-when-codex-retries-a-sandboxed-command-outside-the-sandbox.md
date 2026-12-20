---
id: expect-a-fresh-approval-when-codex-retries-a-sandboxed-command-outside-the-sandbox
created: 2026-12-20
status: active
supersedes: null
category: permissions
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.179.0
---

# Expect a fresh approval when Codex retries a sandboxed command outside the sandbox

## TL;DR

Approving a command once no longer covers its unsandboxed retry; from 0.179.0 the escalation asks again.

## Why it matters

The release gives only the new requirement. This lesson's inference: an unattended job that relied on one approval covering the rerun will now meet a second request.

## How to apply

Expect a second approval request when Codex retries a command that failed in the sandbox without sandbox restrictions, and do not script around the first approval covering it.

Checked: Release note quoted; `codex --help` on 0.179.0 shows `--approve-for-me`. The retry prompt itself was not exercised.

> "Require separate approval when retrying a sandboxed command without sandbox restrictions.", openai/codex release notes 0.179.0

## Related

[[set-approvals-reviewer-explicitly-because-codex-0-176-0-sends-approval-requests-to-you-by]]
