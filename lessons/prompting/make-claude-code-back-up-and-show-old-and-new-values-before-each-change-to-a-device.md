---
id: make-claude-code-back-up-and-show-old-and-new-values-before-each-change-to-a-device
created: 2026-12-20
status: active
supersedes: null
category: prompting
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/15-mind-blowing-ways-to-use-claude-in-2027_8ccw0DznyRQ_20261214.txt
---

# When Claude Code changes settings on a device, require a backup first and a yes per change with old and new values

## TL;DR

For a router or similar device, put in the prompt: back up all settings first, show the old and new value for every fix, wait for approval before each one, and run a test after every change.

## Why it matters

In Nate Herk's Wi-Fi example the agent ran speed tests, read signal data and found three problems, and the prompt makes every change reversible and individually approved. The same prompt ends with a before and after measurement, so the result is checkable.

## How to apply

Paste a prompt of this shape into Claude Code: run a speed test, check channel, band and settings, back up all router settings before changing anything, show the old and new value for every fix and wait for a yes before each one, run a speed test after every change, and finish with speed before and after. Per the video, this can only optimize what the plan already provides.

Checked: No settings key, flag or command claimed; this is a prompt pattern from the creator's example, the outcome figures (90 to 292 Mbps) are the creator's report of a LinkedIn post.

## Related

[[enumerate-forbidden-actions-when-computer-use-drives-a-live-account]]
