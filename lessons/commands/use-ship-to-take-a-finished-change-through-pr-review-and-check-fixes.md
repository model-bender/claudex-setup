---
id: use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes
created: 2026-12-05
status: active
supersedes: null
category: commands
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/39-essential-claude-code-tricks-in-just-17-minutes_hdFfDdPXRVk_20261205.txt
---

# Type /ship when a change is done to open the PR, review it and keep fixing checks and comments

## TL;DR

When a change is finished, run `/ship`: Claude commits, pushes, opens the GitHub pull request, reviews it, then keeps watching it, fixing failing checks and answering review comments until it is ready. Merging stays with you.

## Why it matters

It carries the review all the way to the pull request without you shepherding each step. The speaker says Boris Cherny uses it all day.

## How to apply

Run `/ship` from the Claude Code CLI in your local clone. Use `/steward` if the PR is already open and you want to skip the review. Merge the PR yourself when it is ready. Limits from the docs check: pick auto mode if the watch should run unattended (in Manual mode Claude waits at each prompt); no watch starts on native Windows, in `bypassPermissions` mode or in a background session; and in a public repository `/ship` does not commit your uncommitted changes, so commit them on a branch first.

Checked: Live docs at code.claude.com fetched 2026-12-05 (ship-command): needs Claude Code v2.1.330 or later and GitHub CLI 2.63 or later; steps are pull request, review with /code-review, watch, then 'merge it yourself'; during a watch Claude Code blocks commands that merge, approve, turn on auto-merge or force-push. `/ship` string present in Claude Code 2.1.337 binary. The transcript says it will not merge until you give it permission to be more autonomous. The docs describe no such switch: they say to merge it yourself, and list the cases where a watch can still lead to a merge (auto-merge already on for the PR, a message you type while Claude is idle, which lifts the limits while it answers, or a permission rule or hook that lets commands past them). So that part of the transcript is stated here only as 'merging stays with you'. The docs page does not use the word beta, which is the speaker's.

## Related

[[use-steward-to-watch-an-open-pr-and-skip-the-review]]
