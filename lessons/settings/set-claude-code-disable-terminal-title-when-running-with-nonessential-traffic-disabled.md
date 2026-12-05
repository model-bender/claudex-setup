---
id: set-claude-code-disable-terminal-title-when-running-with-nonessential-traffic-disabled
created: 2026-12-05
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Set CLAUDE_CODE_DISABLE_TERMINAL_TITLE when running with nonessential traffic disabled

## TL;DR

Terminal titles cost a model request each, and with nonessential traffic disabled they now work again; CLAUDE_CODE_DISABLE_TERMINAL_TITLE is the switch to stop them.

## Why it matters

Anyone using the one-flag privacy or offline bundle gets titles (and their requests) back after this fix, which can surprise metered or gateway setups.

## How to apply

If you want no title requests, set `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1` alongside `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`.

Checked: `command grep -c -a -- 'CLAUDE_CODE_DISABLE_TERMINAL_TITLE'` on the 2.1.337 binary returned 15.

> "Fixed missing terminal titles with `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` set: each takes a model request, and `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` stops them (anthropics/claude-code#106307)", Claude Code CHANGELOG 2.1.337

## Related

[[flip-all-outbound-traffic-off-with-claude-code-disable-nonessential-traffic]]
