---
id: give-codex-skills-self-describing-names-because-since-0-176-0-the-models-skill-catalog-omits
created: 2026-12-13
status: active
supersedes: null
category: skills
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/pull/65812
---

# Give Codex skills self-describing names, because since 0.176.0 the model's skill catalog omits descriptions by default

## TL;DR

From Codex 0.176.0 the model-facing skill catalog lists each skill by its name and file path (or package locator) only, so the name and path are all the catalog tells the model about a skill.

## Why it matters

With descriptions left out by default, a skill whose name says little about its purpose gives the model nothing else in the catalog to go on. The PR's tests track description edits and "their budget impact". Since catalog entries no longer carry descriptions under the default, description length stops weighing on the catalog, and matters again only where `omit_skill_descriptions` is set to false.

## How to apply

Rename Codex skills so the name states the task (for example `match-settings-to-the-task`), then check a vague skill still triggers; if a skill set depends on descriptions, set `omit_skill_descriptions = false` under `[features]` in config.toml (or pass `--disable omit_skill_descriptions`).

Checked: `codex features list` on Windows Codex 0.177.1 prints `omit_skill_descriptions  stable  true`; `--disable <FEATURE>` is listed in `codex --help` on 0.177.1; the string `omit_skill_descriptions` occurs 8 times in the 0.177.1 native binary; PR #65812 merged 2026-12-05 and is listed in the rust-v0.176.0 release (published 2026-12-10).

> "Make `omit_skill_descriptions` stable and enable it by default. Catalog entries retain the skill name and its file path or executor package locator. Set `features.omit_skill_descriptions` to `false` to include descriptions.", openai/codex PR #65812 (shipped in rust-v0.176.0)

