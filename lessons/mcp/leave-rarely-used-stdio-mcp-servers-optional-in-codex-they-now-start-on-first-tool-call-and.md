---
id: leave-rarely-used-stdio-mcp-servers-optional-in-codex-they-now-start-on-first-tool-call-and
created: 2026-12-05
status: active
supersedes: null
category: mcp
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.172.0
---

# Leave Rarely Used stdio MCP Servers Optional in Codex: They Now Start on First Tool Call, and Only Required Ones Start Up Front

## TL;DR

Since 0.172.0 Codex shows an optional stdio server's tools from its cached list and launches the process only when one is called; servers marked required still connect at startup.

## Why it matters

Startup cost was the usual reason to prune seldom-used MCP servers. With lazy start that cost is paid only by sessions that use the server, so pruning buys nothing, while a server whose startup you depend on (a side effect, a health check) will now not run until its first call.

## How to apply

Stop removing stdio servers for startup time. Mark as required only the servers a session must not start without, and if one server misbehaves under lazy start, turn the behaviour off with `--disable mcp_lazy_stdio_startup` for that run.

Checked: `codex features list` on 0.174.0 shows `mcp_lazy_stdio_startup  stable  true`; the native binary carries "required MCP servers failed to initialize"; PR openai/codex#62366 (merged 2026-11-18): "Required servers still establish a live connection at startup." The exact required key in the MCP server table was not confirmed against the config reference.

> "Optional stdio MCP servers with cached tool lists now start on their first tool call by default.", Codex CLI release notes 0.172.0
