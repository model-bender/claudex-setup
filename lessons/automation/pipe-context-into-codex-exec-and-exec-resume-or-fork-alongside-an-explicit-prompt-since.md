---
id: pipe-context-into-codex-exec-and-exec-resume-or-fork-alongside-an-explicit-prompt-since
created: 2026-12-20
status: active
supersedes: null
category: automation
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.178.0
---

# Pipe context into codex exec (and exec resume or fork) alongside an explicit prompt, since stdin is now appended as a block

## TL;DR

From 0.178.0 `codex exec resume` and `codex exec fork` append piped input to an explicit prompt, and `codex exec --help` on 0.179.0 says the same for a fresh run: the input arrives as a `<stdin>` block.

## Why it matters

Scripts can keep the instruction fixed in the argument and feed variable data (a diff, a log, test output) through the pipe, for fresh runs and for follow-ups on a saved session.

## How to apply

Run `git diff | codex exec resume --last "review this diff for missing tests"`; close the pipe before waiting for output, as the help text warns.

Checked: `codex exec resume --help` on 0.179.0: "With an explicit prompt, piped stdin is appended as a `<stdin>` block. If you open a pipe, close it before waiting for output", and it documents `--last`; `codex exec --help` says the same for a fresh run.

> "Both now append piped input to an explicit prompt.", openai/codex release notes 0.178.0

## Related

[[replace-codex-cloud-and-codex-apply-in-scripts-with-codex-exec-cloud-which-exits-with-an]]
