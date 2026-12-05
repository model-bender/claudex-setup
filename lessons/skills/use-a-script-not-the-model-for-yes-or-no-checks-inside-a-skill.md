---
id: use-a-script-not-the-model-for-yes-or-no-checks-inside-a-skill
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/austin-marchese/7-claude-skills-but-they-get-increasingly-more-powerful_qUApfGl0Xgk_20261130.txt
---

# In a Skill, Let the Model Generate Options but Verify Facts With a Script

## TL;DR

Use the model for creative work with many good answers and code for checks with one right answer. A skill that finds domain names should check availability with a script, because the model will claim a domain is free when it is not.

## Why it matters

Austin Marchese learned this the hard way: without a programmatic check, Claude tells you a domain is available when it is not and you waste time verifying. Availability is a lookup, not a judgment call, so it belongs in code.

## How to apply

In the skill text, state which steps are creative (naming ideas) and which are lookups with one right answer (domain availability, whether a link loads). For the lookups, add the line Austin uses, 'write a programmatic script to verify domain availability', so the skill checks in code instead of answering from memory. He applies the same rule to verification in general: the more you can verify programmatically, the better.

Checked: No settings key, flag or command claimed: this is a skill-writing pattern. The nearest library lesson, automation/default-to-a-deterministic-script-reserve-the-agent-sdk-for-unbounded-loops, is about hosting automations, not about fact checks inside a skill.

## Related

[[skills-add-scripts-to-avoid-repeated-api-scaffolding]], [[tell-claude-to-write-a-script-and-not-open-the-big-file]]
