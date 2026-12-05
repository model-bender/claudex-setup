---
id: tune-claude-code-webfetch-silence-ms-when-a-slow-site-stalls-webfetch
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Tune CLAUDE_CODE_WEBFETCH_SILENCE_MS when a slow site stalls WebFetch

## TL;DR

WebFetch now abandons a connection that sends no data for 30 seconds, separate from the overall deadline, and the silence limit is configurable.

## Why it matters

A site that streams slowly after a quiet start can now fail where it used to succeed; the overall deadline variable does not fix that.

## How to apply

Raise `CLAUDE_CODE_WEBFETCH_SILENCE_MS` (or set 0) for known slow sources; otherwise fetch the page with curl.

Checked: `command grep -c -a -- 'CLAUDE_CODE_WEBFETCH_SILENCE_MS'` on the 2.1.337 binary returned 4.

> "Improved WebFetch to give up after 30 seconds with no data from a site, instead of a minute or more. Set `CLAUDE_CODE_WEBFETCH_SILENCE_MS` to change the limit (0 turns it off)", Claude Code CHANGELOG 2.1.336

## Related

[[override-the-300-second-webfetch-deadline-when-a-fetch-must-wait]]
