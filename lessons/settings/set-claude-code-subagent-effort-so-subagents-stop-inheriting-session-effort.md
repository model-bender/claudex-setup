---
id: set-claude-code-subagent-effort-so-subagents-stop-inheriting-session-effort
created: 2026-11-06
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
  - https://www.reddit.com/r/ClaudeCode/comments/1xlgb5q/claude_code_21316_subagent_effort_is_now_its_own/
---

# Set CLAUDE_CODE_SUBAGENT_EFFORT So Subagents Stop Inheriting the Session's Effort

## TL;DR

Since 2.1.316, CLAUDE_CODE_SUBAGENT_EFFORT sets the effort level subagents run at when nothing else names one, so a session at high or xhigh no longer pays that rate for every grep-and-read subagent.

## Why it matters

Before, subagents inherited the session's effort, and the only workaround was a hook that rewrote effort per spawn. 2.1.317 also changed subagents on a different model from the main conversation to use that model's saved effort or its default instead of the session's.

## How to apply

Put CLAUDE_CODE_SUBAGENT_EFFORT=low or medium in your shell or the settings env block, keep the session itself at high, and check that a spawned subagent reports the lower level. The variable is only the fallback. An agent file's own `effort:` line wins over it, an `effort` passed on the Agent call wins over the file, and `CLAUDE_CODE_EFFORT_LEVEL` wins over all three, so leave that one unset if you want levels per agent. A level set for the current turn, such as a skill's `effort:`, and the level of the subagent doing the spawning also win over the variable. It does not reach forks, forked skills or teammates: a fork runs at its parent's effort. Claude passes an Agent-call `effort` only when you or an instruction such as a skill asks for a level, so write that request into the skill when you want one.

Checked: Claude Code 2.1.346 installed. Live docs https://code.claude.com/docs/en/sub-agents.md and https://code.claude.com/docs/en/env-vars.md fetched 2026-12-13 with curl: "The parameter overrides the `effort` field" and "The `CLAUDE_CODE_EFFORT_LEVEL` environment variable takes precedence over both"; the variable applies only to a subagent with no `effort` field or parameter, after `CLAUDE_CODE_EFFORT_LEVEL` and the spawning subagent's or the turn's level; "It doesn't apply to forks, forked skills, or teammates." The 2.1.346 binary carries the Agent tool's "Set this ONLY when the user, or instructions such as CLAUDE.md or a skill, explicitly ask" and "a fork runs at your own effort". It ships no readable source, so the order rests on the docs. (First checked on the 2.1.318 binary: CLAUDE_CODE_SUBAGENT_EFFORT 8 hits, in the env-var registry beside CLAUDE_CODE_SUBAGENT_MODEL.)

> "2.1.316: Added `CLAUDE_CODE_SUBAGENT_EFFORT` to set the effort level subagents run at when nothing else names one, instead of inheriting the session's", Claude Code CHANGELOG 2.1.316

## Related

[[set-a-subagent-effort-level-through-the-agent-tool]]
