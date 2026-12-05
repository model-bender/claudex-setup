---
id: turn-on-code-mode-in-the-agent-sdk-by-passing-the-env-var-through-the-settings-option
created: 2026-12-05
status: active
supersedes: null
category: settings
tool: claude-code
source_type: post
sources:
  - https://x.com/lydiahallie/status/2127944306036260945
---

# Turn on Code Mode in the Agent SDK by passing the env var through the settings option

## TL;DR

In the Agent SDK, Code Mode is enabled with `settings: { env: { CLAUDE_CODE_EXPERIMENTAL_CODE_MODE: "1" } }`.

## Why it matters

The Code Mode docs cover only the shell and ~/.claude/settings.json, so SDK users would not find this route. It is still experimental.

## How to apply

Add `settings: { env: { CLAUDE_CODE_EXPERIMENTAL_CODE_MODE: "1" } }` to the `query()` options and confirm the session actually runs in Code Mode before relying on it.

Checked: `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` present in the 2.1.337 binary (6 lines). Agent SDK TypeScript reference documents a `settings` option ("Inline settings object, a settings file path, or an inline JSON string"). The code-mode docs page does not mention the SDK, so the SDK route rests on the team member's reply and was not run. The snippet is the second paragraph of the same post.

> "it's already live in the SDK! you have to pass it through the settings option, still experimental though 🙏", Lydia Hallie (Anthropic, Claude Code; not yet in the voices file)

## Related

[[try-claude-code-code-mode-for-tasks-with-many-tool-calls]]
