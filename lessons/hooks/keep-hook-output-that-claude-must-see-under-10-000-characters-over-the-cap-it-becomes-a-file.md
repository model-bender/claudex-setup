---
id: keep-hook-output-that-claude-must-see-under-10-000-characters-over-the-cap-it-becomes-a-file
created: 2026-12-20
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1yianpd/claude_isnt_nerfed_claude_code_is/
---

# Keep hook output that Claude must see under 10,000 characters: over the cap it becomes a file path plus a 2,000-character preview

## TL;DR

A SessionStart hook that printed a 12,740-byte CLAUDE.md gave the model only a roughly 2 KB preview, and the rest was saved to disk, so Claude seemed to ignore rules it never received.

## Why it matters

The hook reports success and the saved-file notice is easy to miss, so instructions the model never received look like model drift.

## How to apply

Keep any hook output the model must see under 10,000 characters, or have the hook emit a short directive naming the file to read in full, and check the transcript to confirm the read happened.

Checked: Live docs https://code.claude.com/docs/en/hooks (fetched with curl): additionalContext, systemMessage, initialUserMessage and plain stdout are capped at 10,000 characters; over the cap (except PreCompact stdout) Claude Code saves the output to a session-directory file and replaces it with the path and a preview of up to the first 2,000 characters; "Claude Code doesn't ask Claude to read the file". The poster's 12,740 bytes is over that cap, consistent. The post's "2K = threshold" reading is wrong; the cap is 10,000.

> "stop sending the entire manual as hook output. Send a short instruction that tells Claude where the canonical file is and to read it completely before responding or doing task work.", u/360VideoGuy on r/ClaudeCode

## Related

[[desktop-app-hides-sessionstart-hook-output]]
