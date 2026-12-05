---
id: session-resume-keyboard-shortcuts
created: 2026-04-25
status: active
supersedes: null
category: workflows
sources:
  - transcripts/ray-amjad/vibe-coding-news-this-week_20260307.txt
  - transcripts/ray-amjad/anthropic-just-added-these-features-to-claude-code_20260424.txt
---

# Master /resume Keyboard Shortcuts for Fast Session Navigation

## TL;DR

In /resume: Space previews, Ctrl+B filters to the current git branch, Ctrl+R renames, Ctrl+A shows all projects, Ctrl+W shows all worktrees.

## Why it matters

Session management is a daily friction point. Knowing keyboard shortcuts means you can resume the right session, see its state, rename it for clarity, and switch between projects in seconds rather than scrolling through undifferentiated session lists.

## How to apply

Type `/resume`, or `claude --resume` with no arguments, to open the picker. Keyboard shortcuts: Space=preview session contents without resuming (Ctrl+V also works on terminals that do not capture it as paste), Ctrl+B=filter to sessions from the current git branch (press again to show all branches), Ctrl+R=rename the highlighted session, Ctrl+A=toggle showing all projects on this machine vs. the current repository, Ctrl+W=show all worktrees of the current repository (only shown in multi-worktree repositories). Do not press the bare letters: any printable character other than Space, j or k starts a search. To name a session: `/rename [name]` or press Ctrl+R in the resume list. Then resume by name: `claude --resume youtube`. Use these to maintain a coherent multi-session workspace across long projects.

Corrected in place on 2026-12-05: the lesson gave the keys as bare P, B, R and A and said B shows branches from compaction, which the current docs contradict.

Checked: Live docs https://code.claude.com/docs/en/sessions.md (Use the session picker) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (the picker's hint list in the binary binds `ctrl+a`, `ctrl+b`, `ctrl+w`, `space` and `ctrl+r`): '`Space` | Preview the session content.', '`Ctrl+R` | Rename the highlighted session', '`Ctrl+A` | Show sessions from all projects on this machine.', '`Ctrl+B` | Filter to sessions from the current git branch.' and '`/` or any printable character other than `Space`, `j`, or `k` | Enter search mode and filter sessions.'
