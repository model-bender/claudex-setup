---
id: park-human-only-notes-in-claude-md-html-comments
created: 2026-09-12
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/simon-scrapes/37-cheat-codes-to-level-up-in-claude-code-in-19-minutes_RDeofKimDxo_20260910.txt
---

# Park Notes-to-Self in CLAUDE.md HTML Comments, Not in Headed Sections

## TL;DR

Anything in CLAUDE.md that exists for you rather than for Claude belongs in an HTML comment block, which can span multiple lines. Only write a heading and a section when the content is meant to change Claude's behaviour.

## Why it matters

Every heading in CLAUDE.md reads as an instruction and spends part of a limited instruction budget, so notes you wrote for your own orientation compete with the rules you actually want followed. The video's rule is blunt: only write subsection headers if they benefit Claude, and put anything that is only for your benefit in comment notation. It goes further and claims Claude spends no tokens on those comments, and the docs confirm it for block-level comments: they are stripped before the content is injected into Claude's context. Two limits apply: comments inside code blocks are preserved, and a comment is still visible when Claude opens CLAUDE.md directly with the Read tool.

Corrected in place on 2026-12-05: the lesson called the no-tokens claim unverified, but the current docs state it.

## How to apply

Move orientation notes, reminders and personal context in CLAUDE.md into block-level HTML comments and keep the headed sections for rules you want applied. Audit existing sections with the same test: if deleting it would not change Claude's behaviour, it is a note.

Checked: Live docs https://code.claude.com/docs/en/memory.md fetched 2026-12-05 with curl, Claude Code 2.1.337 installed: 'Block-level HTML comments (`<!-- maintainer notes -->`) in CLAUDE.md files are stripped before the content is injected into Claude's context. Use them to leave notes for human maintainers without spending context tokens on them. Comments inside code blocks are preserved. When you open a CLAUDE.md file directly with the Read tool, comments remain visible.' Docs only; no string for the stripping was looked up in the binary.

