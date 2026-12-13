---
id: set-approvals-reviewer-explicitly-because-codex-0-176-0-sends-approval-requests-to-you-by
created: 2026-12-13
status: active
supersedes: null
category: permissions
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.176.0
---

# Set approvals_reviewer explicitly, because Codex 0.176.0 sends approval requests to you by default even under workspace-write

## TL;DR

Codex 0.176.0 flipped the default reviewer to the human, so anyone relying on the old automatic review must now opt in with `approvals_reviewer`.

## Why it matters

Interactive sessions that used to flow through auto review start stopping for you, and combined with 0.174.0 (exec honours the configured reviewer and declines when it is a human) an unattended `codex exec` job with no explicit reviewer now declines every approval request instead of proceeding.

## How to apply

Put `approvals_reviewer = "auto_review"` next to `approval_policy` in config.toml for setups that should keep automatic review, or pass `--approve-for-me` on a single run; after upgrading, check the first unattended exec run's stderr for the human-reviewer warning.

Checked: PR #66480 body ("Route approval requests to the user by default, including for OpenAI sessions with workspace-write permissions", merged 2026-12-08); on Windows Codex 0.177.1 `codex -c approvals_reviewer="auto_review" features list` loads cleanly while `approvals_reviewer="bogus"` fails with "failed to load bootstrap configuration"; `--approve-for-me` listed in both `codex --help` and `codex exec --help` on 0.177.1.

> "Approval requests now go directly to you by default. Automatic review remains available through `approvals_reviewer`.", Codex CLI release notes 0.176.0 (PR openai/codex#66480)

## Related

[[after-codex-0-174-0-give-unattended-codex-exec-jobs-an-automatic-reviewer-or-they-decline]]
