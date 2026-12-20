---
id: sum-cache-reads-from-the-subagents-directory-too-or-a-runaway-subagent-tree-looks-like-a
created: 2026-12-20
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1yjb58m/i_thought_anthropic_nerfed_my_limits_turns_out_my/
---

# Sum cache reads from the subagents directory too, or a runaway subagent tree looks like a limits nerf

## TL;DR

A session's subagent logs live in a separate subagents folder, so counting only the parent transcript hides most of the spend: in the post, one session's main log plus its 44 subagent logs held 87% of a week's cache reads (4.74B tokens).

## Why it matters

The poster's subagent usage rose 261% across the last two workweeks while main sessions fell 3%, which looked like lowered limits until the logs were split.

## How to apply

When auditing usage, sum cache_read_input_tokens for the parent .jsonl and for the session's subagents folder separately, deduplicated by message id and request id, before concluding that limits changed.

Checked: ~/.claude/projects/<project>/<session-id>/subagents directories exist locally (ls); the string "subagents/" appears in the 2.1.353 binary. The 261% and 87% figures are the poster's own, unverified.

> "For anyone digging through their own logs: I filtered for Opus 5.5, deduplicated by message ID and request ID, then summed cache\_read\_input\_tokens separately for the main files and the subagents directory.", u/the-worst-dev on r/ClaudeCode

## Related

[[dedupe-on-message-id-when-summing-tokens-from-claude-code-transcripts]]
