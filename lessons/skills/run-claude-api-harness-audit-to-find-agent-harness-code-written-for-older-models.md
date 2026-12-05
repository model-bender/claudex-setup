---
id: run-claude-api-harness-audit-to-find-agent-harness-code-written-for-older-models
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Run /claude-api harness-audit to find agent harness code written for older models

## TL;DR

After a model upgrade, /claude-api harness-audit scans your own agent harness code (not prompts) for scaffolding the newer model no longer needs and proposes a diff.

## Why it matters

prompt-audit only covers instruction text; loop caps, forced sub-agents and injected reminders in code are a separate class of stale workaround.

## How to apply

Run `/claude-api harness-audit` in a repo that builds agents on the Claude API or SDK and review the proposed diff before applying.

Checked: `command grep -c -a -- 'harness-audit'` on the 2.1.337 binary returned 10.

> "Added `/claude-api harness-audit` to find agent harness code written for older models (loop limits, sub-agents, context management, injected reminders, session-start code) and propose fixes as a diff", Claude Code CHANGELOG 2.1.335

## Related

[[claude-api-prompt-audit-finds-old-model-prompt-patterns]]
