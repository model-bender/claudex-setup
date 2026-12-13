---
id: use-the-proactive-output-style-to-stop-routine-questions
created: 2026-12-13
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/simon-scrapes/28-life-changing-concepts-to-use-in-claude-in-2027__QZPcKw8eRo_20261206.txt
---

# Switch to the Proactive output style so Claude makes routine calls instead of stopping to ask

## TL;DR

Run /output-style proactive before a long job so Claude starts work and makes reasonable assumptions on routine decisions. Say in the brief which decisions stay yours.

## Why it matters

Simon Scrapes recommends it for big jobs left to run without you. Per the docs the style does not change the permission mode, so permission prompts still appear, and it checks in the conversation before deleting data or changing a shared or production system.

## How to apply

Run /output-style proactive (or set "outputStyle": "Proactive" in settings, matching the capital letter). Then name in the prompt what you want to decide yourself, for example anything sent to a client or anything about pricing. This lesson's inference: the brief wording is a prompt instruction, not a setting the style reads.

Checked: Claude Code 2.1.346: binary contains the outputStyle Proactive string; live docs code.claude.com/docs/en/output-styles list Proactive as a built-in style, /output-style <style> as the switch, and the outputStyle setting (case-sensitive). Docs confirm permission mode is unchanged.

