---
id: review-one-risky-connected-app-tool-yourself-in-codex-while-auto-review-handles-the-rest
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.172.0
---

# Review One Risky Connected-App Tool Yourself in Codex While Auto Review Handles the Rest

## TL;DR

An `approvals_reviewer` set on a single app tool overrides the reviewer of the app, the connected account and the session, so one write tool can require you while the others stay on automatic review.

## Why it matters

Until 0.172.0 the reviewer applied to every tool of an app, so the choice was to approve all of a connector's calls by hand or none. The calls worth a human look are a few outward-facing writes (create an event, send a message).

## How to apply

In `config.toml` add a table for the tool and set the reviewer, for example `[apps.calendar.tools.calendar_create_event]` with `approvals_reviewer = "user"`. Codex matches the raw tool name first, then its title; managed requirements can still cap the choice.

Checked: `approvals_reviewer` present in the 0.174.0 native binary (11 standalone hits); the TOML shape, precedence order and name matching read from PR openai/codex#62360 (merged 2026-11-18). Not applied to any config.

> "Set an approval reviewer for individual connected app tools in `config.toml`.", Codex CLI release notes 0.172.0

## Related

[[codex-approve-for-me-keeps-review-without-prompt-friction]]
