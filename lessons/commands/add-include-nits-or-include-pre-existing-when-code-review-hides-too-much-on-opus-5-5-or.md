---
id: add-include-nits-or-include-pre-existing-when-code-review-hides-too-much-on-opus-5-5-or
created: 2026-12-20
status: active
supersedes: null
category: commands
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Add --include-nits or --include-pre-existing when /code-review hides too much on Opus 5.5 or Fable

## TL;DR

Below max effort, /code-review on those models now reports bugs only; ask for nits explicitly.

## Why it matters

A clean review may just mean the nits were filtered, which matters for style or legacy-code audits.

## How to apply

Run `/code-review --include-nits` for style passes and `--include-pre-existing` to surface older defects; 2.1.352 extends this to `claude -p` and VS Code.

Checked: `command grep -c -a -- include-nits` on the 2.1.353 binary returned 3.

> "Changed `/code-review` in the terminal and cloud, on Opus 5.5 and Fable below max effort, to look for missed bugs and hide minor findings; `--include-nits` or `--include-pre-existing` shows them", Claude Code CHANGELOG 2.1.348 and 2.1.352

## Related

[[review-md-cap-nits-and-list-paths-to-skip]]
