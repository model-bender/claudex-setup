---
id: prove-the-idea-on-the-cheapest-model-first
created: 2026-12-05
status: active
supersedes: null
category: model-selection
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-paid-claude-1-10-100-and-1-000-to-build-a-video-game_TqsT28sRag8_20261126.txt
---

# Prove an idea on the cheapest model before spending on a bigger one

## TL;DR

To find out whether an idea works, start on the cheapest model every time. One dollar of Haiku 5.5 produced a playable game, enough to prove the concept.

## Why it matters

Haiku spent 98 cents over 29 rounds (about 3 cents a round, about two hours) and built a real, playable game with seven missions, traffic and code-generated radio. It looked crude (boxes for buildings and car) but the logic and physics worked, which is what a proof of concept needs.

## How to apply

Run the first version on Haiku with a small budget. Once the concept is proven, invest more to improve looks and performance.

Checked: The lesson names no mechanism beyond the model. `claude-haiku-5-5` is present in the installed Claude Code 2.1.337 binary. The speaker ran Claude Code headless with a dollar cap per tier and does not name the flag; `claude --help` on 2.1.337 lists `-p, --print` and `--max-budget-usd <amount>`, which fit that description (this lesson's inference). The spend, round count and game contents are his report of a single run per tier, not independently verified.

## Related

[[minimum-viable-model-year-ago-test]], [[route-tasks-to-a-model-by-the-cost-of-being-wrong-not-difficulty]], [[walk-a-skill-down-the-model-and-effort-ladder-to-find-the-cost-floor]]
