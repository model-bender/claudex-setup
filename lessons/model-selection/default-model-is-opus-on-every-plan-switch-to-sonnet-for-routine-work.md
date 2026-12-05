---
id: default-model-is-opus-on-every-plan-switch-to-sonnet-for-routine-work
created: 2026-12-05
status: active
supersedes: null
category: model-selection
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/unfortunately-never-hitting-your-claude-limit-is-too-easy_H2nWsau3ItE_20261202.txt
---

# The default model is now Opus on every plan, so switch to Sonnet for routine work

## TL;DR

If you never set a model, Claude Code runs Opus on everything, on Pro as well since v2.1.280 (September 2026). Pick Sonnet for routine tasks and keep the bigger models for work that needs them.

## Why it matters

The transcript cites Anthropic's help center saying that spending Opus on routine work is the fastest way to drain a daily limit. In the speaker's logs the average Fable request cost about three and a half times an Opus request, and Opus about two and a half times a Sonnet request.

## How to apply

Check the current model with /model at the start of a session and choose Sonnet (for example /model sonnet) for routine edits. Move up only when the task is hard. The speaker's reason for choosing at the start is that switching model mid-chat discards the prompt cache. From the docs check: Default can resolve to something else when your organization sets a default model, when `ANTHROPIC_DEFAULT_MODEL` is set, or when a choice is recorded on your account, so read what /model shows.

Checked: Confirmed in live docs at code.claude.com (fetched with curl 2026-12-05) model-config page: 'default' resolves to Opus 5.5 on Pro, Max, Ultra, Team, Enterprise and the Anthropic API; before v2.1.280 it resolved to Sonnet 5 on Pro and Team Standard. The npm registry dates v2.1.280 to 2026-09-22, which fits the speaker's 'September'. The help center sentence is confirmed word for word on support.claude.com, article 'Models, usage, and limits in Claude Code' (fetched 2026-12-05): 'Spending Opus on routine work is the fastest way to drain a daily limit.' `claude --help` on installed Claude Code 2.1.337 lists the `sonnet` alias for `--model`, and the model-config page lists it for `/model`. The cost ratios are from the speaker's own logs and were not verified.

## Related

[[model-selection-opus-sonnet-haiku-use-cases]]
