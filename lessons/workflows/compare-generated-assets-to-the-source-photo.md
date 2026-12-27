---
id: compare-generated-assets-to-the-source-photo
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/tristen-o-brien/claude-just-got-a-massive-upgrade-my-favorite-use-case-yet_c8JNaLgilyc_20261224.txt
---

# Compare generated assets with the source photo before accepting them

## TL;DR

For a fidelity-sensitive cleanup, compare each returned image to the original and reject changes to identifying details.

## Why it matters

O'Brien reports polished wardrobe assets with wrong buttons or pockets. Comparing the original and generated versions exposed those errors.

## How to apply

Give Claude Code both images. Ask what changed about the object rather than which image looks better, and send mismatches back for correction.
