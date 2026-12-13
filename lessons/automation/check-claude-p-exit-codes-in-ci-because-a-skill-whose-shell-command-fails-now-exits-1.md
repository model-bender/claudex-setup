---
id: check-claude-p-exit-codes-in-ci-because-a-skill-whose-shell-command-fails-now-exits-1
created: 2026-12-13
status: active
supersedes: null
category: automation
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Check claude -p exit codes in CI because a skill whose shell command fails now exits 1

## TL;DR

Skills with inline shell injection that fail now fail the pipeline instead of passing silently.

## Why it matters

Scheduled jobs that used to report success on a broken skill will now go red, which is correct but may surprise.

## How to apply

Make `!command` preprocessing in skills robust (`|| true` only where failure is acceptable) and alert on non-zero exits.

Checked: Behavioural.

> "Changed `claude -p` with text or JSON output to exit with status 1, not 0, when a skill or custom command can't build its prompt, such as when its shell command fails", Claude Code CHANGELOG 2.1.346

## Related

[[expect-claude-p-to-exit-1-with-is-error-true-when-auto-mode-cannot-check-an-action]]
