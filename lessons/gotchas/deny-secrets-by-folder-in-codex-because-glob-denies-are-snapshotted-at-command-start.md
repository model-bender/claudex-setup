---
id: deny-secrets-by-folder-in-codex-because-glob-denies-are-snapshotted-at-command-start
created: 2026-12-06
status: active
supersedes: null
category: gotchas
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Deny secret files by folder or exact path in Codex, not only by glob: glob matches are snapshotted when each sandboxed command starts

## TL;DR

A deny glob such as "**/*.env" covers only files that exist when the sandboxed process launches, so a matching file created later stays readable to that process, including a long-running shell, watcher or dev server.

## Why it matters

The glob reads like a standing rule, but a secret written mid-run (a generated .env, a fetched credential) is not protected, while a denied folder keeps covering files added to it later.

## How to apply

Keep secrets in a fixed folder and deny the folder (for example "secrets" = "deny" under `":workspace_roots"`) or the exact paths; treat glob denies as cover for files that already exist, and restart long-running sandboxed processes after new secret files appear.

Checked: Codex-cli 0.174.0 on WSL2, temp CODEX_HOME, profile with "secrets" = "deny" and "**/*.env" = "deny", files written from outside while the sandboxed command slept: secrets/new.txt (created mid-run) gave "Permission denied", but late.env (created mid-run) printed its contents (exit 0). Live permissions docs say the same ("Don’t rely on a glob to block newly created files in that running process") and add `glob_scan_max_depth` for unbounded `**` patterns on Linux, WSL and Windows.

> "To apply deny globs using these options, Codex expands them to concrete paths before launching each command. New matching paths are not automatically added to that command’s sandbox restrictions.", Michael Bolin

## Related

[[give-a-codex-agent-a-named-permission-profile-that-denies-credentials]]
