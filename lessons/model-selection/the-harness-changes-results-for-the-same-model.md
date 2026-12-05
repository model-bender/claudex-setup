---
id: the-harness-changes-results-for-the-same-model
created: 2026-12-05
status: active
supersedes: null
category: model-selection
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-tested-9-ways-to-use-claude-code-for-free-3-are-worth-it_YHRCFtHD5yo_20261126.txt
---

# Test the harness as well as the model: the same model scored differently in OpenCode and Claude Code

## TL;DR

In the speaker's test the same DeepSeek model scored 97.8% inside Claude Code (6 cents for the five jobs) and 100.6% inside OpenCode (free) on the same jobs. If you run non-Claude models, try them in a harness built for swapping models before judging them.

## Why it matters

The gap came mostly from one job: inside Claude Code DeepSeek went well over the one-page limit, while in OpenCode the same model wrote a tight summary with every page number correct. The speaker's explanation (his opinion) is that OpenCode was built to have models switched in and out, while Claude Code was designed around the Claude models.

## How to apply

When evaluating a cheap or free model, run the same real job through more than one harness (Claude Code and OpenCode in his test) and compare outputs, not just model names.

Checked: No mechanism named. 'Open Code' in the transcript is OpenCode. The transcript names the model 'DeepSeek-V 4.1 Flash'; that name and the scores (the speaker's own scale, which goes above 100%) were not independently verified. Single test by the speaker.

## Related

[[retune-skills-when-you-swap-model-or-harness]], [[battle-test-a-skill-in-a-second-agent-harness]]
