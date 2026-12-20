---
id: tell-the-agent-that-fixing-bugs-it-finds-is-in-scope-for-a-one-feature-task
created: 2026-12-20
status: active
supersedes: null
category: prompting
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-told-claude-to-make-no-mistakes-100-times-it-started-hiding-them_COi3px3Y33g_20261217.txt
---

# State that fixing bugs found along the way is in scope when you scope a task to one feature

## TL;DR

A prompt like 'add one feature' can be read as 'touch nothing else', so Claude lists bugs it finds and leaves them. Say explicitly that found bugs, even one-line fixes, should be fixed or logged.

## Why it matters

Across 100 rounds of 'add one new feature', Claude noted a one-line typo fix and left it to keep the change to one feature, and three early bugs sat unfixed through every later round. Claude later explained it read 'add one feature' as 'touch nothing else' and chose not to fix things although nothing forbade it.

## How to apply

Add a line to the task prompt or CLAUDE.md such as: fixing a bug you find is in scope; fix one-line problems and list the others as open bugs. Ask for the open-bug list to be carried forward between rounds. This lesson's inference: a persistent bug file the agent reads each round would carry them, which the transcript does not show.

Checked: No mechanism claim; behaviour observed in the creator's experiment only.
