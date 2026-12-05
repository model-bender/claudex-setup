---
id: symlink-one-shared-rules-directory-into-every-repo
created: 2026-09-12
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/simon-scrapes/37-cheat-codes-to-level-up-in-claude-code-in-19-minutes_RDeofKimDxo_20260910.txt
---

# Keep One Shared Rules Directory and Symlink It Into Every Repo

## TL;DR

The rules folder follows symlinks, so maintain a single rules directory above your projects and symlink it into each repo instead of copying the same standards into every one. A link whose target is outside the working directory counts as an external import: the linked rules do not load until you approve external imports for that project, and after that only the ones without a `paths` field load.

## Why it matters

Copied rule files drift: you fix a standard in one repo and the other five keep the old wording. One physical directory behind symlinks means every repo picks up the edit. The catch is that a shared directory above your projects is outside each repo's working directory, so its rules do not load until you approve them once per project, and its path-scoped rules never load through the link.

Corrected in place on 2026-12-05: the lesson said the glob front matter still decides which linked file loads when, and did not mention the approval step, which the current docs contradict.

## How to apply

Put the shared rule files in one top-level directory, symlink it into .claude/rules inside each repo, and keep repo-specific rules as real files alongside it. Approve the external imports dialog at the start of the first interactive session in each repo. Keep any rule that needs a `paths` glob as a real file in the repo, since a linked rule with a `paths` field does not load. To skip the approval altogether, keep the shared rules in `~/.claude/rules/`, where they apply to every project on your machine. Skills are not safe to symlink this way because their frontmatter is not portable across tools.

Checked: Live docs https://code.claude.com/docs/en/memory.md (Share rules across projects with symlinks) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (the approval dialog's text, "This project's CLAUDE.md or .claude/rules imports files outside the current working directory.", is in the binary): 'Claude Code treats a symlink whose target is outside your working directory like an external import. The linked rules don't load until you approve external imports for the project, and after that only the ones without a `paths` field load.' and 'Claude Code asks for that approval once per project, in a dialog at the start of an interactive session.' The rule that linked files with a `paths` field do not load is from the docs alone.

