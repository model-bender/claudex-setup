---
id: keep-a-feature-map-from-the-users-point-of-view
created: 2026-12-05
status: active
supersedes: null
category: context-management
tool: [claude-code, codex]
sources:
  - transcripts/nate-herk-ai-automation/spacex-engineer-explains-the-new-rules-of-building-with-ai_M7DZS0WnrGA_20261205.txt
---

# Keep a feature map: every feature of the app listed from the user's point of view

## TL;DR

Maintain a list of every feature in the app as a user sees it, so the agent can resolve a vague reference without guessing.

## Why it matters

The video reports that Lauren Tan's team uses one: when someone says 'that thingy up in the left sidebar', the agent already knows what is meant. The video brings it up under its rule about having Claude use what it built the way a real person would; that the map also hands a verifying agent the list of things a user can do is this lesson's inference.

## How to apply

Write the map as a file in the repo that names each feature and where it appears in the interface, and point the agent at it. The file form is this lesson's inference; the video only describes it as a list.

Checked: No mechanism named.

