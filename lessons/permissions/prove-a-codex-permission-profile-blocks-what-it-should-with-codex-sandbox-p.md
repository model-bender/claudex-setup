---
id: prove-a-codex-permission-profile-blocks-what-it-should-with-codex-sandbox-p
created: 2026-12-06
status: active
supersedes: null
category: permissions
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Prove a Codex permission profile blocks what it should by running `codex sandbox -P <profile> -- <cmd>`

## TL;DR

Before trusting a custom permission profile, run a command it should stop (a write to a read-only folder, a read of a denied file, a request to a denied domain) under `codex sandbox --permission-profile <name> --` and confirm it fails.

## Why it matters

A wrongly wired profile looks the same as a working one until the agent does the thing it was meant to stop. `codex sandbox` applies the same config and OS enforcement outside an agent session, so the check costs no model call.

## How to apply

From the repo root (the command treats cwd as the workspace root; `-C <dir>` changes it), run for example `codex sandbox -P dev -- bash -c 'echo x > .vscode/settings.json'` and expect "Read-only file system" on Linux or "Operation not permitted" on macOS. Use capital `-P`: lowercase `-p` layers a config profile file, not a permission profile.

Checked: `codex sandbox --help` on codex-cli 0.174.0 lists `-P, --permission-profile <NAME>`, `-p, --profile <CONFIG_PROFILE>` ("Layer $CODEX_HOME/<name>.config.toml on top of the base user config") and `-C, --cd <DIR>`. Ran it on WSL2 with a temp CODEX_HOME: a profile extending ":workspace" with ".vscode" = "read" returned "bash: line 1: .vscode/settings.json: Read-only file system".

> "This is commonly used to test out the profile, ensuring that the sandbox prevents the behavior it was designed to block.", Michael Bolin

## Related

[[make-a-test-commit-after-adding-deny-entries-to-a-codex-permission-profile]]
