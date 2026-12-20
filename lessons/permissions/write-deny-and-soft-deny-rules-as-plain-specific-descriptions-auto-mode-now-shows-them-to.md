---
id: write-deny-and-soft-deny-rules-as-plain-specific-descriptions-auto-mode-now-shows-them-to
created: 2026-12-20
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Write deny and soft_deny rules as plain, specific descriptions: auto mode now shows them to Claude

## TL;DR

Since 2.1.353 auto mode shows Claude the block rules from your settings (permissions.deny, autoMode.soft_deny, autoMode.hard_deny), so it runs into them less often.

## Why it matters

A rule Claude can read up front is one it runs into less often, so fewer of its actions are blocked and retried.

## How to apply

Keep each deny and soft_deny entry explicit and specific about what is off limits; `claude auto-mode defaults` prints the built-in rules and `claude auto-mode config` prints the rules in use.

Checked: `command grep -c -a -- hard_deny` on the 2.1.353 binary returned 11; `claude auto-mode --help` on 2.1.353 lists `config` and `defaults`.

> "Changed auto mode to show Claude the block rules from your settings (`permissions.deny`, `autoMode.soft_deny`, `autoMode.hard_deny`), on every provider, so it runs into them less often", Claude Code CHANGELOG 2.1.353

