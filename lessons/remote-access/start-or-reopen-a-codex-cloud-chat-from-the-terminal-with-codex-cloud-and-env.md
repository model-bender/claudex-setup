---
id: start-or-reopen-a-codex-cloud-chat-from-the-terminal-with-codex-cloud-and-env
created: 2026-12-05
status: active
supersedes: null
category: remote-access
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.174.0
---

# Start or Reopen a Codex Cloud Chat From the Terminal With codex --cloud and --env

## TL;DR

From 0.174.0 the CLI opens a session on Codex Cloud directly: `codex --cloud` for a new chat, `codex resume --cloud` for an existing one, `--env <ENV_ID>` to pick the saved Cloud environment.

## Why it matters

Handing a long task to a cloud environment no longer means leaving the terminal for the web or desktop app, and the terminal remembers the environment chosen per project.

## How to apply

From the project directory run `codex --cloud --env <ENV_ID> "<prompt>"` for work that should outlive the laptop, and `codex resume --cloud` to pick it up again. The environment must already exist.

Checked: `codex --help` and `codex resume --help` on 0.174.0 both list `--cloud` ("Open the session on Codex Cloud") and `--env <ENV_ID>` ("Use this saved Cloud environment when starting a thread with --cloud"). No cloud session was started.

> "Start a Cloud chat with `codex --cloud`, or reopen one with `codex resume --cloud`. Use `--env <ENV_ID>` to choose an environment for a new chat.", Codex CLI release notes 0.174.0

