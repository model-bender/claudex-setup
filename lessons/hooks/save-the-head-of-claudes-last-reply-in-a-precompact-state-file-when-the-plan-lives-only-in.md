---
id: save-the-head-of-claudes-last-reply-in-a-precompact-state-file-when-the-plan-lives-only-in
created: 2026-12-13
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1ybqmu2/i_halved_claude_codes_autocompact_window_for_a/
---

# Save the head of Claude's last reply in a PreCompact state file when the plan lives only in prose

## TL;DR

A PreCompact hook writes a state file (task list, step in progress, last request, start of last reply) and a SessionStart hook with matcher "compact" puts it back after the summary, so a plan that existed only as reply text survives.

## Why it matters

A state file built only from the task-list tool loses a plan that was never put in a task list, and the compaction summary drops it.

## How to apply

In the PreCompact hook, also store the first N characters of the last assistant reply; reload the file from SessionStart with matcher "compact" (two failures and a gate test are described in the post).

Checked: Live hooks docs (code.claude.com/docs/en/hooks) list "compact" as a SessionStart source "after compaction"; PreCompact is a string in the 2.1.346 binary (grep -c -a = 9). The 800-character figure and the zero-failure counts are the author's own.

> "Saving the first 800 characters of the last reply fixed that.", u/NextSoftware8102 on r/ClaudeCode

## Related

[[precompact-hook-reinjects-context-to-survive-compaction]]
