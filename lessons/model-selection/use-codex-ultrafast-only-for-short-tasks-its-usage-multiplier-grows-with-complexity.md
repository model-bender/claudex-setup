---
id: use-codex-ultrafast-only-for-short-tasks-its-usage-multiplier-grows-with-complexity
created: 2026-10-02
status: active
supersedes: null
category: model-selection
tool: codex
sources:
  - transcripts/nate-herk-ai-automation/i-tested-codex-s-500-mo-ultrafast-what-you-need-to-know_pY5_Ux_YJjo_20261002.txt
  - https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast
---

# Use Codex Ultrafast Only on Short Tasks, Because the Usage Cost Multiplier Grew With Task Complexity

## TL;DR

In one creator's tests, Codex's top speed tier was much faster but ate far more weekly usage on a long task. It was a better trade on a small one.

## Why it matters

When this was filed, Ultrafast needed GPT-6 Astra and the $500 a month plan; since 2026-11-20, OpenAI says Sol Ultrafast is on the $200 Pro plan too (see the correction below). On a long video-editing task at extra high reasoning, ultrafast took about 19 minutes and 17% of the weekly limit, against about 50 minutes and 4% for standard: roughly 2.5x faster for roughly 4x the usage, and the creator judged the output worse. On a short resource-guide task it took 1 min 43 s against 13 min, and the usage was 3% against 1%, with output they rated about equal. They concluded the multiplier gets worse as tasks get more complex and they would reach for it only when pressed for time on small work. These figures are one creator's observation on their own plan.

## How to apply

Leave Codex on standard speed for long, multi-step work. Switch to the fastest tier only for short, well-scoped tasks where you are against a clock, and compare the usage meter before and after the first few runs. If you are constantly hitting limits, fix that before buying a speed tier.

Verified: codex-cli 0.160.0: binary contains `service_tier`, `service_tiers` and `additional_speed_tiers` fields and a `/fast` command. The string 'ultrafast' is not in the binary, so the tier name, its plan gating and all speed and usage figures come only from the transcript.

Corrected 2026-12-06 against OpenAI's post of 2026-11-20 and codex-cli 0.174.0: the post says "Sol Ultrafast is now available on the $200 Pro plan" and puts the gain at "up to 4.5× faster token generation", so the $500 plan is no longer the only way in. On 0.174.0 `codex features list` shows `ultrafast_mode` as stable and on, and the binary has an `ultrafast` service tier ("The fastest available responses for latency-sensitive work."). The usage figures above are still one creator's tests on an earlier version.

## Related

[[leave-codex-fast-mode-off-unless-against-a-clock]], [[codex-fast-mode-type-fast-to-toggle]]
