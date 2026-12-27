---
id: pin-the-inference-region-as-well-as-the-model
created: 2026-12-27
status: active
supersedes: null
category: settings
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21354
---

# Pin the Bedrock inference region as well as the model

## TL;DR

When regional routing matters, map a full Anthropic model ID to an approved regional inference profile in `modelOverrides`.

## Why it matters

A full ID pins a version. Without a regional profile for that version, the default route can use a global profile.

## How to apply

For Bedrock Invoke, map the exact model ID to an approved regional profile ID or ARN. If none exists for that version, choose one with an approved profile.

Checked against the Claude Code 2.1.354 changelog with 2.1.358 installed and the live [reference](https://code.claude.com/docs/en/model-config.md).

> "On Amazon Bedrock, a full model ID such as `claude-opus-5-6` can go to the `global.` profile if your region has none; to stay in your region, map it to a regional profile in `modelOverrides`", Claude Code CHANGELOG 2.1.354
