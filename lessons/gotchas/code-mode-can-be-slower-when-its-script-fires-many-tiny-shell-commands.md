---
id: code-mode-can-be-slower-when-its-script-fires-many-tiny-shell-commands
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-code-just-silently-released-a-cheaper-mode_80fV5H-Wc_4_20261126.txt
---

# Expect Code Mode to be slower when its script spawns many small shell commands

## TL;DR

In Nate Herk's tests on his Windows machine, a broken-link job took 3 minutes in Code Mode instead of 27 seconds, because its script launched over 100 separate shell commands, about one per link, and each one started a new shell. Without Code Mode, Claude checked all the links in one command.

## Why it matters

Code Mode is pitched as the cheaper mode, and in his five comparisons it did use about 35% fewer input tokens: about 60,000 tokens of setup per message with it off against about 38,000 with it on, because the tool list is replaced by one code tool. Weighted by what cached tokens cost, the saving was closer to 17%. Accuracy was identical, but Code Mode was faster on only two of the five comparisons and slower on the other three. The same job with Code Mode off also took 12 seconds on one run and 36 on the next, so single runs are weak evidence. These are his measurements on small jobs, not an Anthropic figure.

## How to apply

If a Code Mode run is slow, press Ctrl+O to open the transcript viewer, expand the Code row and look for a loop that starts one shell command per item. Asking Claude to batch that work into one command or one script is this lesson's inference; the video did not test it. Time a task more than once before deciding Code Mode is faster or slower for it. For when to turn Code Mode on at all, see the linked lesson.

Checked: 2026-12-05 on Claude Code 2.1.337: command grep -c -a CLAUDE_CODE_EXPERIMENTAL_CODE_MODE on the binary found 6 matching lines. The code-mode docs page (curl) confirms that Ctrl+O opens the transcript viewer, where each piece of code is a collapsed Code row you can expand, and it says nothing about speed. The timing and token figures are the presenter's own test and were not reproduced.

## Related

[[try-claude-code-code-mode-for-tasks-with-many-tool-calls]]
