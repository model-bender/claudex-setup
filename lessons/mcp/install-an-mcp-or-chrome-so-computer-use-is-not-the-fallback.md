---
id: install-an-mcp-or-chrome-so-computer-use-is-not-the-fallback
created: 2026-12-13
status: active
supersedes: null
category: mcp
tool: claude-code
sources:
  - transcripts/simon-scrapes/28-life-changing-concepts-to-use-in-claude-in-2027__QZPcKw8eRo_20261206.txt
---

# Set up an MCP server or Claude in Chrome first so Claude does not fall back to slow screen control

## TL;DR

Claude tries the most precise route to an app: an MCP server, then Bash, then Claude in Chrome for browser work, and only then computer use on the screen. Computer use is the broadest and slowest. This lesson's inference: wire up the faster routes for tools you use often.

## Why it matters

Simon Scrapes describes the same ordering for Claude controlling Mac apps with no connection, with clicking the screen as the last resort. The docs confirm the order and say screen control is reserved for native apps, simulators and tools without an API.

## How to apply

This lesson's inference from the docs order (the docs say Claude uses an MCP server or Claude in Chrome when you have one set up; neither source tells you to install one): for a service you automate often, add its MCP server, and for web tasks, set up Claude in Chrome. Expect computer use only for native apps, simulators or tools with no API. Simon Scrapes himself presents screen control as useful for legacy desktop apps.

Checked: Claude Code docs code.claude.com/docs/en/computer-use (fetched 2026-12-13): lists MCP server, Bash, Claude in Chrome, then computer use in that order. The transcript lists connectors, commands, browser, screen; same order.

## Related

[[prefer-chrome-over-computer-use-dispatch-for-browser-tasks]]
