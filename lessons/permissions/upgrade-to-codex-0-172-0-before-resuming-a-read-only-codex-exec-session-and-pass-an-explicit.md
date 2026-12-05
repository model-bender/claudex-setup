---
id: upgrade-to-codex-0-172-0-before-resuming-a-read-only-codex-exec-session-and-pass-an-explicit
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.172.0
---

# Upgrade to Codex 0.172.0 Before Resuming a Read-Only codex exec Session, and Pass an Explicit Override to Change Its Permissions

## TL;DR

Before 0.172.0 `codex exec resume` applied the current process's sandbox defaults, so a session started read-only could resume with workspace write access; now it restores what the session saved.

## Why it matters

A read-only review or audit session silently gained write access on resume whenever the configured default was wider. The fix also means a resume no longer picks up a new default, so widening or narrowing a resumed session now takes an explicit flag.

## How to apply

Stay on 0.172.0 or later for any workflow that resumes read-only exec sessions. To change permissions on resume, pass the sandbox or permission selection on the `codex exec resume` command; extra directories go through `--add-dir`.

Checked: `codex exec resume --help` exists on 0.174.0; the widening case ("A session started with `:read-only` can therefore resume with workspace write access when the configured default is `:workspace`") read from PR openai/codex#62194 (merged 2026-11-18). 0.174.0 notes add "Read-only chats retain their restrictions across repeated resumes." Not reproduced.

> "`codex exec resume` restores saved sandbox permissions, the working directory, and workspace roots unless explicitly overridden.", Codex CLI release notes 0.172.0

## Related

[[pass-trust-to-codex-exec-and-review-in-untrusted-checkouts]]
