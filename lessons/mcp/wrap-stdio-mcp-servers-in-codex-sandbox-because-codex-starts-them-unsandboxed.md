---
id: wrap-stdio-mcp-servers-in-codex-sandbox-because-codex-starts-them-unsandboxed
created: 2026-12-06
status: active
supersedes: null
category: mcp
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Wrap each stdio MCP server's command in `codex sandbox --permission-profile`, because Codex starts MCP servers unsandboxed

## TL;DR

Set the server's `command = "codex"` with `args = ["sandbox", "--permission-profile", "<profile>", "--", <original command and args>]`, and give that profile `":root" = "read"`, write access only to the server's data and cache folders, and `network.enabled = false`.

## Why it matters

Otherwise a stdio MCP server runs with your full user rights over files and network, and Codex will not guess a profile for it.

## How to apply

Create the data folder before first launch (a profile can grant write to a folder, but the sandbox cannot create it). For an npm server, cache the pinned package first with `npx -y --package=<pkg>@<version> -c true` so the sandboxed `npx --offline <pkg>@<version>` starts with no network.

Checked: `codex sandbox --help` (0.174.0) shows `-P, --permission-profile`. Ran a temp profile with ":root" = "read", one absolute data path = "write" and network.enabled = false: mkdir of the missing data path failed ("Read-only file system"), a write after creating the folder outside succeeded (exit 0), a cwd write failed and curl failed (exit 6). The MCP server launch itself was not run.

> "For a stdio MCP server configured in config.toml, the Codex harness does not attempt to sandbox the command used to start the server.", Michael Bolin

## Related

[[sandbox-does-not-cover-mcp-servers-or-hooks]]
