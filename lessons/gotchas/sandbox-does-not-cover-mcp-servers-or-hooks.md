---
id: sandbox-does-not-cover-mcp-servers-or-hooks
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
sources:
  - transcripts/simon-scrapes/anthropic-just-rewrote-the-claude-rulebook_BO23yu3MjWs_20261205.txt
---

# Remember that the sandbox covers shell commands only, not connectors or hooks

## TL;DR

Turning on the sandbox does not isolate your hooks or the MCP servers that run on your machine. They still run with access to everything on it.

## Why it matters

The sandbox wraps the shell commands Claude runs, so anything started another way sits outside it. The video says 'connectors and hooks'; the docs are more exact: command hooks and local MCP servers run with your full access.

## How to apply

Treat local MCP servers and hook scripts as trusted code and review them as such. For work that should not have that reach, the video's answer is to move it off your machine into a cloud session (see the cloud session lesson under Related). From the docs check, the local option is to run Claude Code itself inside the sandbox runtime or the dev container, which puts those processes behind a boundary too.

Checked: Live docs at code.claude.com/docs/en (fetched with curl 2026-12-05), sandboxing.md 'What runs outside the sandbox': built-in file and web tools, command hooks, local MCP servers, plugin monitors, LSP servers and status line helpers run with your full access; the 'Scope' section under Limitations names the sandbox runtime and the dev container as the way to put those processes behind a boundary. The `/sandbox` string is present in the installed Claude Code 2.1.337 binary (count 68).

## Related

[[route-bash-into-an-external-sandbox-with-claude-code-shell-prefix-read-and-edit-stay-on-the-host]], [[sandbox-mode-for-safe-exploration]], [[run-long-unattended-jobs-in-a-cloud-session-with-secrets]]
