---
id: declare-codex-plugin-hooks-in-the-root-plugin-json-under-extensions-com-openai-since-0-175-0
created: 2026-12-13
status: active
supersedes: null
category: plugins
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.175.0
---

# Declare Codex plugin hooks in the root plugin.json under extensions "com.openai", since 0.175.0 runs them only from there and only after hook approval

## TL;DR

Before 0.175.0 Codex skipped hooks in Agent Plugins even when declared; now it runs hooks declared in the root manifest's `extensions` -> `com.openai` object, gated by hook trust, and ignores hooks that only an overlay manifest declares.

## Why it matters

A cross-tool plugin that declares its hooks only in the legacy Codex overlay manifest, beside a root `plugin.json` with no `com.openai` extension, gets no hooks in Codex and no warning. In `codex-rs/plugin-materialization/src/agent_plugin_manifest.rs` on main, that overlay branch sets `resolved.paths.hooks = None` under the code comment "A root manifest must opt in to hooks through its own OpenAI extension." Per PR #65316, hook files must be regular files inside the bundle without traversing symlinks, and the hooks get the plugin's isolated `PLUGIN_DATA` directory.

## How to apply

Put the hooks declaration in the root `plugin.json` under `"extensions": {"com.openai": {"hooks": ...}}`, keep hook files as regular files inside the bundle (no symlinks), and expect users to approve the hooks through Codex's existing hook approval flow.

Checked: Release notes 0.175.0 line quoted above; PR #65316 body ("Discover hooks through the root manifest's `extensions.com.openai.hooks` declaration. File declarations must point to regular files inside the bundle without traversing symlinks."); `codex-rs/plugin-materialization/src/agent_plugin_manifest.rs` on main reads `extensions.get("com.openai")` and clears `resolved.paths.hooks` for the overlay path with the comment quoted in "why"; `codex features list` on 0.177.1 shows `hooks stable true` and `plugin_hooks removed false`. Not exercised with a real plugin install.

> "Agent Plugins can now declare hooks in `plugin.json` using the existing hook approval flow.", openai/codex PR #65316 (shipped in rust-v0.175.0)

## Related

[[repackage-plugins-to-the-agent-plugins-spec]]
