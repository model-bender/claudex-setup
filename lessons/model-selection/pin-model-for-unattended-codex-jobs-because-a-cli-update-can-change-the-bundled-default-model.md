---
id: pin-model-for-unattended-codex-jobs-because-a-cli-update-can-change-the-bundled-default-model
created: 2026-12-13
status: active
supersedes: null
category: model-selection
tool: codex
source_type: canonical
sources:
  - https://openai.com/index/introducing-gpt-6-3-astra/
  - https://github.com/openai/codex/releases/tag/rust-v0.177.3
---

# Pin the model for unattended Codex jobs, because a CLI update can change the bundled default model

## TL;DR

Codex 0.177.3 made GPT-6.3 Astra the default in its bundled catalog, so a codex exec job that sets no model moves to a new model on a routine update; pin the model for jobs not yet re-tested.

## Why it matters

The model change arrives through a CLI update, not through a config change of the user's own, so a job tested on one model can start running on another without notice. It is not a one-off: [[try-gpt-6-1-sol-before-astra-for-long-codex-runs]] records gpt-6.1-sol becoming the bundled default in 0.159.1.

## How to apply

After each Codex update, confirm which model every unattended job uses. Set `model` in config.toml or in the job's profile layer, or pass `-m <model>` on its command line (the `-c` route is deprecated since 0.175.0, see [[move-codex-per-run-overrides-off-c-which-since-0-175-0-hard-fails-on-any-key-outside-a-fixed]]), and move the pin only after a trial run on the new default.

Checked: Release-notes line as quoted in the parent's Checked section (rust-v0.177.3, published 2026-12-11). `-m` is listed among the dedicated flags in the -c lesson (from `codex --help` on 0.177.1). No job was run. The second source is the release page the quoted line comes from.

> ""GPT-6.3 Astra is now the default model in the bundled catalog and is available on Amazon Bedrock and Google Vertex AI.", Codex CLI release notes 0.177.3"

## Related

[[keep-codexs-sandbox-and-approval-review-on-while-trialling-gpt-6-3-astra-since-openai]]
