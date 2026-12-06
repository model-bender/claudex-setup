---
id: use-keyed-tables-not-arrays-for-codex-config-another-layer-may-extend
created: 2026-12-06
status: active
supersedes: null
category: configuration
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Use keyed tables, not arrays, for Codex config another layer may extend: a higher layer replaces an array whole

## TL;DR

When project config, a profile or a `-c` override sets an array such as `shell_environment_policy.exclude`, every entry from the lower layers is dropped, while table entries such as `[shell_environment_policy.filters] "GH_TOKEN" = "exclude"` merge key by key.

## Why it matters

A small project-level override can silently re-expose a secret that the user-level exclude list hid, with no error.

## How to apply

Prefer the keyed form where one exists (env `filters`, permission-profile filesystem paths and network domains); when you must override an array, restate the full list in the higher layer.

Checked: Codex-cli 0.174.0, temp CODEX_HOME, `codex sandbox -P :workspace -- env`: user config `exclude = ["FOO_A"]` hid FOO_A, but adding `-c 'shell_environment_policy.exclude=["FOO_B"]'` brought FOO_A back; with `[shell_environment_policy.filters] "FOO_A" = "exclude"` plus `-c 'shell_environment_policy.filters.FOO_B="exclude"'` both were hidden. Only the `-c` layer was tested, not a project .codex/config.toml. The live config-basic docs show the keyed `filters` form.

> "Tables are merged recursively, with the higher-precedence source winning when values conflict. Arrays are replaced as a whole.", Michael Bolin

## Related

[[strip-tokens-from-codex-commands-with-shell-environment-policy-exclude]]
