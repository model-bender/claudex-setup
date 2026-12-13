---
id: allow-saved-ssh-and-cloud-logins-in-the-sandbox-explicitly-with-sandbox-filesystem-allowread
created: 2026-12-13
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Allow saved SSH and cloud logins in the sandbox explicitly with sandbox.filesystem.allowRead or sandbox.credentials.preset

## TL;DR

Sandboxed git over SSH or cloud CLIs that relied on ~/.ssh or ~/.aws now fail until you allow-list the path.

## Why it matters

Default-hidden credentials shrink what a prompt-injected sandboxed command can steal, but break existing workflows silently.

## How to apply

Allow only the specific key path via `sandbox.filesystem.allowRead` rather than setting the preset to "none"; 2.1.346 adds that on Linux, writes to hidden ~/.ssh, ~/.aws, ~/.okta now fail with an error.

Checked: `grep -c -a sandbox.credentials` on the 2.1.346 binary = 11 hits.

> "Changed sandboxed commands to no longer read saved SSH, cloud and similar logins by default; allow one with `sandbox.filesystem.allowRead`, or all with `sandbox.credentials.preset` set to `"none"`", Claude Code CHANGELOG 2.1.341
