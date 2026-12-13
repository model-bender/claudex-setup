---
id: move-codex-per-run-overrides-off-c-which-since-0-175-0-hard-fails-on-any-key-outside-a-fixed
created: 2026-12-13
status: active
supersedes: null
category: configuration
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.175.0
---

# Move Codex per-run overrides off -c, which since 0.175.0 hard-fails on any key outside a fixed legacy list

## TL;DR

`codex -c key=value` is deprecated and now rejects any key not on its legacy list with an error, so scripts and aliases built on `-c` can break on upgrade.

## Why it matters

A wrapper, alias or scheduled job that passes a newer key through `-c` stops at startup with "unknown configuration field" rather than running; older keys still work, so the breakage is selective and easy to miss until the one job that uses a new key fails.

## How to apply

Replace `-c` overrides with the dedicated flag where one exists (`-m`, `-s`, `-a`, `--approve-for-me`, `--add-dir`), or put the settings in a layer file and select it with `-p <name>` (loads `$CODEX_HOME/<name>.config.toml` over the base config); keep `-c` only for keys it still accepts, and test each wrapper once after upgrading.

Checked: On Windows Codex 0.177.1: `codex -c not_a_real_key=1 features list` exits with "Error: unknown configuration field `not_a_real_key` for -c/--config. Use a dedicated flag or set the key in config.toml."; `-c default_permissions="workspace-guarded"` and `-c model_reasoning_effort="high"` are still accepted; `codex --help` describes `-c` as "Deprecated. Override a legacy configuration key." and `-p, --profile` as "Layer $CODEX_HOME/<name>.config.toml on top of the base user config". PR #65357 body: "Reject unknown keys even without `--strict-config`".

> "Deprecated `-c` and `--config` and restricted them to legacy configuration keys. Use dedicated flags or `config.toml` for other settings.", Codex CLI release notes 0.175.0 (PR openai/codex#65357)

## Related

[[use-keyed-tables-not-arrays-for-codex-config-another-layer-may-extend]]
