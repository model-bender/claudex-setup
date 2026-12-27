---
id: remove-skip-grammar-rules-when-opus-prose-turns-choppy
created: 2026-12-27
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-just-revealed-how-they-actually-use-opus-5-6_4dgCIiKzS8Q_20261222.txt
---

# Remove skip-grammar rules when Opus prose turns choppy

## TL;DR

If shorthand makes an answer difficult to read, try removing the rule that tells Claude to drop grammar while keeping guidance about voice.

## Why it matters

Herk distinguishes older compression instructions from preferences about how the prose should sound.

## How to apply

Find the standing brevity instruction that sacrifices grammar and compare the prose without it. Checked against Anthropic's Opus 5.6 prompting guide on 2026-12-27 with Claude Code 2.1.358 installed.
