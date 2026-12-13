---
id: expect-background-mcp-tool-results-over-50-000-characters-to-arrive-as-a-saved-file-and-read
created: 2026-12-13
status: active
supersedes: null
category: mcp
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Expect background MCP tool results over 50,000 characters to arrive as a saved file, and read the file

## TL;DR

Big background MCP results now land in a file, so write MCP prompts and skills to read the file path instead of expecting inline text.

## Why it matters

Skills that parse a long MCP result inline will see a file pointer instead.

## How to apply

If you author an MCP server, set `anthropic/maxResultSizeChars` in tool metadata only when inline delivery is really needed.

Checked: `grep -c -a maxResultSizeChars` on the 2.1.346 binary = 1 hit.

> "Changed results of background MCP tools over 50,000 characters to be saved to a file, to use less context; a tool can raise this with `anthropic/maxResultSizeChars`", Claude Code CHANGELOG 2.1.346

## Related

[[long-mcp-calls-auto-background-after-two-minutes]]
