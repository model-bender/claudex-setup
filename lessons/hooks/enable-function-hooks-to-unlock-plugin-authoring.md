---
id: enable-function-hooks-to-unlock-plugin-authoring
created: 2026-09-12
status: active
supersedes: null
category: hooks
tool: claude-code
sources:
  - transcripts/ray-amjad/anthropic-just-dropped-the-biggest-claude-code-update-yet_B-YQANvDOq0_20260910.txt
---

# Use the Built-in plugin-authoring Skill to Write Function Hooks: No Environment Flag Needed

## TL;DR

Function hooks no longer sit behind an environment flag. From Claude Code 2.1.287 the built-in plugin-authoring skill is there without one, and it writes and debugs plugins made of function hooks (now documented as mods) from a plain-English description. If CLAUDE_CODE_ENABLE_FUNCTION_HOOKS is still set from early access, remove it: it is ignored.

## Why it matters

Function hooks are middleware around every tool call rather than the allow-or-block shell hooks, so they can rewrite input, cache results, add UI, ask questions, register tools and keep state. Hand-writing that wiring is where people give up; the authoring skill produced a working 300-line hook plus plugins.json and hooks.json from one sentence in the demo.

Corrected in place on 2026-12-05: the lesson told the reader to launch with `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1` and to run `/reload plugins` afterwards. The flag was an early-access gate that current versions ignore, and the reload command is spelled `/reload-plugins` (the id keeps its old name so existing links still resolve).

## How to apply

In an interactive session, run /plugin-authoring (or just ask for a mod, and Claude can load the skill itself) and describe the behaviour you want. Add 'feel free to interview me and give me a few prototypes to play with before you code this up' for anything with a UI or a judgment call. When Claude saves the first file, choose to turn hot reloading on, and the mod loads when the turn ends and reloads after each later change. Run `/reload-plugins` only for a mod you installed or updated from your shell while the session was open.

Checked: Live docs https://code.claude.com/docs/en/plugins/mods/overview.md, https://code.claude.com/docs/en/plugins/mods/create.md and https://code.claude.com/docs/en/commands.md fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (`plugin-authoring` has 19 hits in the binary; `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` still has 3, all in lists of known variable names): 'If you set `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` during early access, remove it. Claude Code v2.1.287 and later ignores it, so setting it to `0` doesn't keep mods off.' and 'Claude can load the skill when you ask for a mod, or you can load it yourself by running `/plugin-authoring` at the Claude Code prompt.'

## Related

[[reload-plugins-after-a-repo-local-plugin-install]]
