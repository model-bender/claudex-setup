---
id: run-a-quarterly-setup-audit-with-fable-then-codex
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
sources:
  - transcripts/nate-herk-ai-automation/39-essential-claude-code-tricks-in-just-17-minutes_hdFfDdPXRVk_20261205.txt
---

# Once a quarter, have Fable and then Codex audit a copy of your whole setup

## TL;DR

Models and harnesses keep changing, so each quarter copy your setup, have Fable read the Claude Code docs plus your folder and report what is stale, then repeat with Codex.

## Why it matters

Nate Herk does this to confirm everything is still synced and still necessary, and that no tokens are wasted on context bloat.

## How to apply

Copy the config folder somewhere safe, run one session with Fable and one with Codex, each told to read the current Claude Code docs and audit the folder for outdated or unnecessary parts. Comparing the two reports and cutting first what both flag is this lesson's inference; Nate only says he has Codex do the same audit after Fable.

Checked: No settings key, flag or command claimed. Fable is a Claude model and Codex is OpenAI's agent (Codex 0.174.0 installed); the audit is a prompt pattern.

## Related

[[run-a-meta-audit-across-all-project-setups]], [[run-doctor-prompt-audit-on-your-own-config-after-a-model-upgrade]]
