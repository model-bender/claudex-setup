---
id: codex-domain-rules-are-not-enforced-until-the-network-proxy-feature-is-on
created: 2026-12-06
status: active
supersedes: null
category: gotchas
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# Set `features.network_proxy = true` or a Codex profile's domain allow and deny rules are not enforced

## TL;DR

`permissions.<name>.network.enabled = true` on its own gives sandboxed commands direct, unrestricted network access; the `[permissions.<name>.network.domains]` rules only apply once the network proxy feature is on.

## Why it matters

The domains table reads like an enforced allowlist, so a profile can look locked down while every host is reachable, including one listed as "deny".

## How to apply

Add `[features] network_proxy = true` next to any profile that has domain rules (or pass `--enable network_proxy` for a one-off test), then confirm a denied host fails under `codex sandbox -P <name>`.

Checked: Ran on codex-cli 0.174.0 (WSL2) with a temp CODEX_HOME and a profile with network.enabled = true and "example.com" = "deny": without the feature `curl https://example.com/` returned http=200; with `codex sandbox --enable network_proxy` it failed (http=000, curl exit 56). `codex features list` shows `network_proxy  experimental  false`. Live permissions docs (developers.openai.com/codex/permissions, curl 2026-12-06): "Network on, proxy off: Commands have direct, unrestricted network access. Domain rules in the permission profile are not enforced.".

> "This grants full network access when the network proxy is disabled.", Michael Bolin

## Related

[[use-codex-requirements-toml-as-the-ceiling-for-a-persistent-agent]]
