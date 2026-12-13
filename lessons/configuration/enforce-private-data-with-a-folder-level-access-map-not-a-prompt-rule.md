---
id: enforce-private-data-with-a-folder-level-access-map-not-a-prompt-rule
created: 2026-12-13
status: active
supersedes: null
category: configuration
tool: claude-code
sources:
  - transcripts/austin-marchese/stop-watching-tutorials-build-these-5-projects-to-10x-your-claude-setup_OopVmTQMh_s_20261211.txt
---

# Restrict what a shared knowledge base exposes with a folder-level access map, not a do-not-share-private-info prompt

## TL;DR

Make one file that lists which folders are public; anything not listed is private and the shared build never reads it. A vague prompt rule is weaker than a concrete folder list.

## Why it matters

Austin Marchese says the biggest objection to sharing a knowledge base is having no concrete way to restrict data, and that an access map of accessible folders, enforced in the structure, is that way.

## How to apply

Keep context in an LLM knowledge base folder with raw and wiki subfolders. Work with Claude to write a single access map file naming public folders. Build the shareable version only from folders on the map. Tighten or open folders later by editing the map.

Checked: No mechanism claim: the access map is a convention the build prompt follows, not a Claude Code feature.

## Related

[[keep-client-deliverables-in-a-client-facing-repo-referenced-by-path]]
