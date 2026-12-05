---
id: stack-several-skills-in-one-prompt
created: 2026-09-12
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/simon-scrapes/37-cheat-codes-to-level-up-in-claude-code-in-19-minutes_RDeofKimDxo_20260910.txt
---

# Name Several Skills in One Prompt and Let Them Compose

## TL;DR

Skills can be invoked together in a single request, so one prompt can produce a draft with one skill and route it through an editing skill on the way out. To load them explicitly, stack them at the start of a terminal message, as in `/skill-a /skill-b do XYZ`: Claude Code expands the first skill plus up to five more.

## Why it matters

Building skills modularly is wasted if you only ever fire one at a time. The example asks for a UGC script and a long-form article and requires both to pass through a humanizer skill, and the same trick stacks a plain-English skill with an anti-slop skill to get both properties in one pass rather than two rounds of manual copy-paste.

Corrected in place on 2026-12-05: the lesson said skills nest up to five levels deep. The documented limit is on stacking, not nesting: the first skill plus up to five more at the start of one message, six in all.

## How to apply

Write the request as an explicit chain: 'create X and Y for my most recent video, and make sure they pass through <skill>'. Keep skill descriptions non-overlapping first, because near-identical descriptions are what stops the right ones activating. When you want certain skills loaded for sure, name them as slash commands at the start of the message and put the request after them; the trailing text goes to each skill as its arguments. This stacking works at the terminal prompt only (the Agent SDK and `claude -p` load just the first skill), and expansion stops at a skill that runs as a forked subagent, such as `/code-review`.

Checked: Live docs https://code.claude.com/docs/en/skills.md (Stack several skills in one message) and https://code.claude.com/docs/en/commands.md fetched 2026-12-05 with curl, Claude Code 2.1.337 installed: 'Claude Code expands the first skill plus up to five more stacked after it. Expansion stops at the first token that isn't an inline user-invocable skill.' and 'typing `/skill-a /skill-b do XYZ` loads both skills and passes the trailing text to each as arguments. Up to six skills can be chained.' Neither page says anything about nesting depth. Docs only; the limit was not looked up in the binary.

## Related

[[chain-skills-with-condensed-handoff-summaries]], [[skills-complementary-not-overlapping]], [[skill-description-is-routing-logic-not-marketing]]
