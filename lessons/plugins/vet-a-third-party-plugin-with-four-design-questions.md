---
id: vet-a-third-party-plugin-with-four-design-questions
created: 2026-12-13
status: active
supersedes: null
category: plugins
tool: claude-code
sources:
  - transcripts/austin-marchese/everything-you-know-about-claude-plugins-is-outdated_ErWXbg3ac-Q_20261209.txt
---

# Before installing a plugin or MCP connector, ask four questions: tool count, distinct descriptions, filtered returns, and a paid maintainer

## TL;DR

A plugin with about 100 tools can do what one or two would, and near-identical descriptions make Claude pick blindly. Check tool count, description overlap, whether it returns only what is needed, and whether someone maintains it.

## Why it matters

Austin Marchese says two plugins doing the same job can differ by 65 times in tokens, and in his example four tools had essentially identical descriptions, so Claude effectively closes its eyes when choosing.

## How to apply

Ask of each plugin: how many tools does one task need, are descriptions clearly different, does it return only what is needed (and use file passing where available), is someone paid to keep it working. Prefer fewer, broader tools. He supplies an audit prompt that applies the four questions across an install; the exact prompt is not in the transcript.

Checked: No mechanism claim. The 65 times figure and the tool counts are his own and unverified.

## Related

[[audit-your-skills-for-routing-collisions]]
