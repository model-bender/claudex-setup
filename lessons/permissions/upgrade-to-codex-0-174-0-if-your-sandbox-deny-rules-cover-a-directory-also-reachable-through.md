---
id: upgrade-to-codex-0-174-0-if-your-sandbox-deny-rules-cover-a-directory-also-reachable-through
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.174.0
---

# Upgrade to Codex 0.174.0 If Your Sandbox Deny Rules Cover a Directory Also Reachable Through a Symlink or Junction

## TL;DR

Before 0.174.0 a writable path that aliased a restricted directory through a symlink (Linux) or junction (Windows) could cover the sandbox's deny masks and read-only mounts.

## Why it matters

A permission profile that denies secret files is only as good as the sandbox's handling of every path to them. Symlinked config and project folders are common, so the hole sat exactly where dotfile-style setups live.

## How to apply

Run 0.174.0 or later on every machine before relying on deny entries or read-only roots, and treat earlier results from a deny-profile session over symlinked paths as unproven.

Checked: PR openai/codex#64415 (merged 2026-11-28) describes the Linux case: a later writable bind "can cover deny masks and read-only mounts that the sandbox already applied", with bwrap regression tests; the Windows junction half (#64416) was not read. Not reproduced locally.

> "Linux and Windows sandboxes also enforce filesystem restrictions when the same directory is reachable through a symlink or junction.", Codex CLI release notes 0.174.0

## Related

[[upgrade-past-2-1-280-for-the-symlink-write-fix]]
