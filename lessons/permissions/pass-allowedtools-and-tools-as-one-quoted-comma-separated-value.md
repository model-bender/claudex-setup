---
id: pass-allowedtools-and-tools-as-one-quoted-comma-separated-value
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Pass --allowedTools and --tools as one quoted comma-separated value

## TL;DR

Multi-value tool lists can now abort launch, so give the whole list as a single quoted argument.

## Why it matters

Scripts and CI jobs using space-separated or repeated values may start failing outright instead of silently misparsing.

## How to apply

Rewrite headless invocations to `--allowedTools "Read,Edit,Write"` (one value); 2.1.337 also fixed launches failing on old tool names or a bare `*` in these lists.

Checked: No mechanism claim beyond CLI flag; flag names exist per changelog text (not re-verified in `claude --help`).

> "Changed `--allowedTools` and `--tools` to stop the launch on some lists given as several values; put the list in one value, such as `--allowedTools "Read,Edit,Write"`", Claude Code CHANGELOG 2.1.333
