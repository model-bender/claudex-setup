---
id: commit-a-threat-model-file-and-point-the-security-review-at-it-or-it-is-regenerated-on-every
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: codex
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Commit a Threat Model File and Point the Security Review at It, or It Is Regenerated on Every Review

## TL;DR

Keep the threat model as its own committed file (the post uses `docs/security/threat-model.md`) and link it in the repo's Codex Cloud review settings, so every review judges changes against the same stated assets and trust boundaries.

## Why it matters

A threat model rebuilt per review can differ from run to run and can never contain what only the team knows. A committed one is reviewed, versioned and corrected like code.

## How to apply

Generate a first draft with the threat model skill, correct it, commit it under `docs/security/`, set it as the threat model source for the repository's Security Review, and revisit it when entry points, trust boundaries or privileged operations change.

Checked: The live docs page for Security Review confirms the behaviour: "If you do not specify a source, Codex regenerates the threat model for every review." The `$threat-model` skill name is from the post and was not run.

> "If a threat model is not specified, Codex will regenerate the threat model for every security review.", OpenAI developer blog

