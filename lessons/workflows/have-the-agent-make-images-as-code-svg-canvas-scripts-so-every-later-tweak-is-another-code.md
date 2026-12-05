---
id: have-the-agent-make-images-as-code-svg-canvas-scripts-so-every-later-tweak-is-another-code
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/
---

# Have the agent make images as code (SVG, canvas, scripts) so every later tweak is another code edit

## TL;DR

For diagrams, posters, UI components and game assets, ask the agent to write SVG, HTML/CSS, canvas, Blender or PDF-generating code rather than using a bitmap image model.

## Why it matters

Code-defined images stay editable by hand or by the model, with real fonts and layers, and avoid the glitches that come from iterating on bitmap output.

## How to apply

Ask for an SVG (or a script that renders the asset) and iterate by telling the agent what to fix; keep a bitmap image model only for photorealistic work.

Checked: No mechanism claim.

> "A model hooked up to a coding agent environment can execute code to generate images.", Simon Willison

## Related

[[generate-editable-architecture-diagram-to-orient-and-target-the-model]]
