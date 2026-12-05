---
id: use-the-preskillshellcommand-hook-to-veto-a-skills-inline-shell-commands-as-it-loads
created: 2026-12-05
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Use the PreSkillShellCommand hook to veto a skill's inline shell commands as it loads

## TL;DR

A PreSkillShellCommand hook can block the inline shell commands that a skill or slash command embeds, before they run at load time.

## Why it matters

Skill inline shell previously ran on permission rules alone; this gives a scriptable gate for third-party skills. A settings file naming it also pops a dialog on older versions.

## How to apply

Add a `PreSkillShellCommand` hook that inspects the command and exits to refuse it for untrusted skills; keep machines on 2.1.332 or later before sharing settings that name it.

Checked: `command grep -c -a -- 'PreSkillShellCommand'` on the 2.1.337 binary returned 28.

> "Added a `PreSkillShellCommand` hook event that can refuse a skill or command's inline shell commands as it loads; on 2.1.331 and older, a settings file naming it opens a dialog at start", Claude Code CHANGELOG 2.1.332

## Related

[[skill-inline-shell-follows-permission-rules-in-auto-mode]]
