---
id: put-strict-rules-in-claude-md-not-memory-md-memory-is-no-longer-presented-as-binding
created: 2026-12-20
status: active
supersedes: null
category: memory
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Put strict rules in CLAUDE.md, not MEMORY.md: memory is no longer presented as binding

## TL;DR

Since 2.1.348 MEMORY.md is no longer presented to Claude as instructions it must follow exactly, so a must-follow rule belongs in CLAUDE.md.

## Why it matters

A rule kept only in a memory entry no longer arrives as a must-follow instruction. This lesson's inference: hard constraints stored there carry less weight than the same line in CLAUDE.md.

## How to apply

Audit MEMORY.md and memory files for must-follow rules and move them into CLAUDE.md or AGENTS.md; keep memory for facts and preferences.

Checked: Changelog text only (behavioural change, no flag to grep); running claude is 2.1.353 so it includes the change.

> "Changed auto memory so that `MEMORY.md` is no longer presented to Claude as instructions it must follow exactly; put strict rules in `CLAUDE.md`", Claude Code CHANGELOG 2.1.348

## Related

[[memory-md-loads-only-200-lines-or-25kb-whichever-comes-first]]
