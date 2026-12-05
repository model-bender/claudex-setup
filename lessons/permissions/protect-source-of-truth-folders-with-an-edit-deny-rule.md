---
id: protect-source-of-truth-folders-with-an-edit-deny-rule
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
sources:
  - transcripts/austin-marchese/anthropic-s-new-rules-for-prompting-claude-in-2027_PI9w5yc3oxc_20261205.txt
---

# Protect a source-of-truth folder with an Edit deny rule instead of a 'do not edit' line

## TL;DR

For folders of originals (raw transcripts, books, call notes), replace the CLAUDE.md line 'do not edit raw files' with a deny rule on editing that path, so no instruction or skill can talk Claude's file tools into changing it.

## Why it matters

The presenter's audit found two skills that had permission to write into his raw folder despite the CLAUDE.md line. He says that once the deny rule is in place Claude cannot edit those files regardless of what an instruction or skill says. The docs back this for the built-in file tools (deny rules are evaluated before allow rules), with the Bash limit noted below.

## How to apply

Add an `Edit(<path>/**)` entry to `permissions.deny`, for example `Edit(/knowledge/raw/**)` in project settings, where per the docs a single leading slash anchors at the project folder. Correction to the transcript, which says Claude can still add files there: per the docs, Edit rules apply to all built-in tools that edit files, and `Write` is covered by the `Edit(path)` rule, so creating a file in that folder with the Write tool is denied too. Plan a separate intake path for new source files. A second limit from the docs: the rule binds the built-in file tools and the Bash commands Claude Code can analyse (redirects, `sed`, `tee`), but a script that opens files itself can still change a denied file, so turn on the sandbox as well if the block has to hold against that.

Checked: Live docs at code.claude.com fetched 2026-12-05 (permissions): 'Edit rules apply to all built-in tools that edit files', and for Write, NotebookEdit or legacy MultiEdit you write `Edit(docs/**)` in place of `Write(docs/**)`; rules are evaluated deny, then ask, then allow; and the warning that in Bash 'some commands can still read or change a denied file', such as a Python or Node script that opens files itself. The transcript's claim that files can still be added under an edit deny rule does not match this and is returned corrected.

## Related

[[restrict-each-role-in-a-self-improvement-loop-so-the-coach-cannot-edit-the-answer-key]], [[split-a-claude-owned-wiki-from-a-read-only-raw-source-folder]]
