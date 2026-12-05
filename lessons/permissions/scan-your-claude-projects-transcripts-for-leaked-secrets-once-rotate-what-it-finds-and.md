---
id: scan-your-claude-projects-transcripts-for-leaked-secrets-once-rotate-what-it-finds-and
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1y0w6wy/agent_transcripts_are_the_new_env/19swsfdpi8lts/
---

# Scan your ~/.claude/projects transcripts for leaked secrets once, rotate what it finds, and shorten cleanupPeriodDays

## TL;DR

Session transcripts are plain JSONL on disk, so any secret an agent ever saw sits there until cleanup; scan the folder with a secret scanner and rotate hits.

## Why it matters

Secrets that reached the model through tool output are stored in the transcript files, outside the repo where normal secret scanning never looks. The same comment adds that cleanupPeriodDays controls how long transcripts hang around (30 days by default).

## How to apply

Run gitleaks or trufflehog against ~/.claude/projects once, rotate anything found, and lower cleanupPeriodDays in settings.json if you do not need old sessions.

Checked: CleanupPeriodDays confirmed in the claude 2.1.337 binary (command grep -c -a gives 19 hits; its schema text reads "Number of days to retain chat transcripts before automatic cleanup (default: 30). Minimum 1."); transcripts under ~/.claude/projects confirmed on this machine; gitleaks and trufflehog not run.

> "the transcripts are plain jsonl under ~/.claude/projects, so point gitleaks or trufflehog at that folder once. whatever it finds already leaked, rotate it", u/Starks1293 on r/ClaudeCode

## Related

[[turn-on-secret-scanning-on-the-git-host-for-agent-config-leaks]]
