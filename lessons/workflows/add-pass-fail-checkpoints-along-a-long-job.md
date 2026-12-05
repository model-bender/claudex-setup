---
id: add-pass-fail-checkpoints-along-a-long-job
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/simon-scrapes/anthropic-just-rewrote-the-claude-rulebook_BO23yu3MjWs_20261205.txt
---

# Put pass or fail checkpoints inside a long job and review the log, not the whole output

## TL;DR

Do not leave checking to the end of an unattended job. Set checkpoints along the way that each come back pass or fail, then read the pass or fail log.

## Why it matters

The same prompt run three times can end in three different outcomes that each look finished at a glance (the video's example, attributed to Lydia Hallie of the Claude Code team: a login migration that leaves the old system running, moves only new sign-ups, or logs every user out). With checkpoints, a run that goes wrong fails early against a check and Claude has to find a fix, and the log is much quicker to review than the whole job.

## How to apply

For each recurring job, write the intermediate conditions that must hold as checks Claude can run and that return pass or fail. Have the run record each result, and review that record first.

Checked: No mechanism named.

## Related

[[exit-2-not-1-in-stop-and-task-completed-gate-hooks]]
