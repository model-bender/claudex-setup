---
id: on-windows-try-codex-prefer-mxc-with-the-elevated-sandbox-as-fallback
created: 2026-12-06
status: active
supersedes: null
category: permissions
tool: codex
source_type: post
sources:
  - https://openai.com/index/inside-the-codex-sandbox/
---

# On native Windows, try `features.prefer_mxc = true` so Codex uses the MXC sandbox when available and falls back to elevated

## TL;DR

Codex can run Windows commands under Microsoft's MXC process isolation, which OpenAI is moving to because the elevated sandbox needs admin setup and leaves sandbox users, ACLs and firewall rules on the host; `features.prefer_mxc` picks MXC when it is available and keeps your configured legacy sandbox as the fallback.

## Why it matters

MXC is opt-in in the standalone CLI, so a Windows install stays on the elevated sandbox until you ask for it.

## How to apply

In the Windows config.toml keep `[windows] sandbox = "elevated"` and add `[features] prefer_mxc = true` (setting `windows.sandbox = "mxc"` instead fails outright when MXC is unavailable), then re-test your deny rules with `codex sandbox -P <profile>`. On 0.174.0 `codex features list` marks prefer_mxc "under development", so try it in one session before making it your default. Only if you drop the elevated fallback, `codex sandbox uninstall` removes the legacy sandbox's machine-wide accounts and network rules.

Checked: Live config reference (developers.openai.com/codex/config-reference, curl 2026-12-06): `features.prefer_mxc` "Prefer MXC for local Windows execution when native capabilities and policy allow it; otherwise retain the configured legacy sandbox and setup. Disabled by default in the standalone CLI", and `windows.sandbox` "mxc | elevated | unelevated ... Explicit mxc selection fails when MXC is unavailable or prohibited by managed requirements". On 0.174.0 (Linux build) `codex features list` shows `prefer_mxc  under development  false`, the binary has `prefer_mxc` (9 hits) and `windows.sandbox` (4 hits), and `codex sandbox --help` lists `uninstall  Remove the legacy Windows sandbox's machine-wide accounts and network rules`. The Windows install (codex-cli 0.174.0) lists `prefer_mxc  under development  false` too. MXC itself was not run.

> "Codex supports an MXC-based sandbox on compatible Windows devices, using native process isolation to restrict commands within the user’s existing environment.", Michael Bolin

## Related

[[upgrade-to-codex-0-174-0-if-your-sandbox-deny-rules-cover-a-directory-also-reachable-through]]
