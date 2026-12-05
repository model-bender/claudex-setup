---
id: set-onfailure-to-block-on-codex-guard-hooks-so-a-hook-that-cannot-run-stops-the-tool
created: 2026-12-05
status: active
supersedes: null
category: hooks
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.173.0
---

# Set onFailure to block on Codex Guard Hooks So a Hook That Cannot Run Stops the Tool

## TL;DR

A Codex hook that fails to run or returns nothing usable lets the action continue by default; since 0.173.0 a per-handler `onFailure` of `block` makes a guard hook fail closed.

## Why it matters

A guard that crashes, times out or cannot start is indistinguishable from a guard with nothing to object to, so the unchecked tool call goes through. PR #62831 states the default stays `continue`, so nothing changes until you opt in.

## How to apply

On every PreToolUse hook that exists to stop something, add `onFailure` set to `block` on that handler in the Codex hooks file. On a PostToolUse hook the same setting withholds the result of a tool that already ran, so use it there only when hiding the output is what you want.

Checked: `onFailure` occurs 69 times in the 0.174.0 native binary, including the string "onFailure:block requires a synchronous hook that supports blocking"; default `continue` and the PostToolUse behaviour read from PR openai/codex#62831 (merged 2026-11-20). Not fired against a live hook.

> "Supported synchronous command and MCP tool hooks can set `onFailure` to `block`. A failed `PreToolUse` check then prevents the tool from running.", Codex CLI release notes 0.173.0

## Related

[[set-onfailure-block-on-guard-hooks-so-they-fail-closed]]
