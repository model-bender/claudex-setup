---
id: a-faster-speed-tier-only-speeds-model-output-not-builds-and-tests
created: 2026-12-06
status: active
supersedes: null
category: model-selection
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast
---

# Before switching to a faster speed tier, check how much of the turn is model output versus builds and tests

## TL;DR

Ultrafast and fast modes speed up token generation only, so a turn dominated by builds, tests, compiles or image generation gets little faster; use the fast tier where the model's own output is most of the wait.

## Why it matters

The advertised multiplier (4.5× faster token generation for Codex Ultrafast) applies to generation, not wall-clock time. A premium tier on a build-bound task, or on a long validation-heavy run you would leave overnight, buys little, while short model-bound turns (UI tweaks, slide or document edits, quick computer-use steps) get most of the gain.

## How to apply

Look at where a recent turn's time went. If it was mostly tool calls, stay on standard; turn the fast tier on for interactive, model-bound iteration and off before a long build-and-test run, and judge it by time to result rather than token speed.

Checked: Codex-cli 0.174.0: `codex features list` shows `ultrafast_mode  stable  true` and `fast_mode  stable  true`; the binary contains the `service_tier` config key, an `ultrafast` tier described as "The fastest available responses for latency-sensitive work." and the keymap action text "Turn Fast mode on or off.". Claude Code 2.1.337 binary defines a `fast` command with description "Toggle fast mode" and argument hint `[on|off]`. The 4.5× figure is the post's own.

> "If most of a turn is spent waiting for a build, test suite, compiler, or other tool call, the overall speedup will be smaller.", Dominik Kundel

## Related

[[use-codex-ultrafast-only-for-short-tasks-its-usage-multiplier-grows-with-complexity]], [[leave-codex-fast-mode-off-unless-against-a-clock]]
