---
id: keep-signed-in-and-anonymous-search-audits-separate
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/jono-catliff/claude-code-ai-seo-get-leads-from-chatgpt-gemini-google-500k-earned_iGZPr1lb_GQ_20261222.txt
---

# Separate signed-in and anonymous results in search audits

## TL;DR

Have Claude Code label results by account state rather than assuming a signed-in answer is what a stranger sees.

## Why it matters

Catliff reports overlap but not identical answers across signed-in, logged-out and API results. Personal context may influence a signed-in reply.

## How to apply

Compare the same prompt on the supported surfaces, keeping citations and recommendations separate for each account state. Label any API results separately too.
