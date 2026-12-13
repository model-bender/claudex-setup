---
id: subagents-now-run-in-the-background-by-default
created: 2026-08-07
status: active
supersedes: null
category: agents
tool: claude-code
source_type: post
sources:
  - https://x.com/bcherny/status/2071647677591466098
---

# Subagents Run in the Background by Default: Wait for the Notification, or Turn Fork Mode Off to Block

## TL;DR

Ordinary subagents now run in the background by default so you can keep talking to Claude while they work. A workflow that assumed a dispatch blocks until its result lands inline must now wait for the completion notification. In an interactive terminal, VS Code or the desktop app, Claude cannot wait for a subagent at all while fork mode is on, which is the default.

## Why it matters

This is a different default from the `/fork` versus `/subtask` split and from the spawn-depth flip-flop, and it is easy to conflate them. It affects plain Task-tool dispatches, so a pattern like "dispatch a reviewer, then act on its verdict in the same turn" quietly stops working as written: the turn continues without the verdict rather than erroring.

## How to apply

Know where the workflow runs. In `claude -p` and the Agent SDK, ask Claude to wait and it can. In an interactive terminal, VS Code or the desktop app, asking for the foreground does nothing while fork mode is on: the Agent call's `run_in_background` is treated as unset there, and an agent file's `background: false` does not help either, because only `background: true` changes anything. To block on a result there, set `CLAUDE_CODE_FORK_SUBAGENT` to `0` in the settings `env` block and restart (Claude then cannot start forks), or run the step as a `context: fork` skill with `background: false`. `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` also makes Claude wait, but it turns off background commands as well. Otherwise write orchestration prompts to wait for the completion notification, which arrives in a later turn, rather than assume inline delivery.

Checked: Claude Code 2.1.346 installed. Live docs https://code.claude.com/docs/en/sub-agents.md and https://code.claude.com/docs/en/skills.md fetched 2026-12-13 with curl: "While fork mode is on, Claude also can't wait for a subagent other than `web-fetch` in interactive terminal, VS Code, or desktop sessions on your machine", and the agent `background` field is described only as "Set to `true` to keep this subagent in the background even when Claude asks to wait for it". The binary says the Agent call's `run_in_background` counts as unset with "subagents forced into the background: in a terminal, the desktop app or the VS Code extension, or with CLAUDE_CODE_FORK_SUBAGENT=1". Observed the same day in an interactive terminal session: an Agent call made with `run_in_background: false` still launched in the background and its reply arrived as a later notification.

> "In the next version of Claude Code: subagents run in the background by default, so you can keep talking to Claude while your subagents work. If you want your agent to run in the foreground, just tell Claude", Boris Cherny

## Related

[[set-background-false-on-forked-skills-you-need-inline]], [[fork-is-now-a-background-session-subtask-is-the-in-session-fork]], [[cross-session-sendmessage-spans-machines-but-holds-for-approval]]
