---
id: return-useful-error-messages-from-your-own-plugin-and-dogfood-it
created: 2026-12-13
status: active
supersedes: null
category: plugins
tool: claude-code
sources:
  - transcripts/austin-marchese/everything-you-know-about-claude-plugins-is-outdated_ErWXbg3ac-Q_20261209.txt
---

# When building your own plugin tools, return only what matters, write errors that say what to do next, and dogfood it

## TL;DR

Design tools around complete jobs, brief Claude in the descriptions, return only needed data, make failures tell Claude the next step, and use the plugin yourself.

## Why it matters

Austin Marchese, from 6,000 plus users on his own plugin, says dumping information does not help Claude, and without a next-step error Claude cannot recover and the user has a bad experience. Dogfooding tests whether Claude decides to call the tools correctly.

## How to apply

Describe each tool like a briefing for a new hire: what it does, when to use it, what inputs it needs. Return filtered data. On failure return an error that says what to try next. Install your plugin in your own setup and check that Claude calls it as expected.

Checked: No mechanism claim.
