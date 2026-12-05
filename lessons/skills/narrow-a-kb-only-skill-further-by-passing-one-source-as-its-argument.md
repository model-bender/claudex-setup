---
id: narrow-a-kb-only-skill-further-by-passing-one-source-as-its-argument
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/austin-marchese/7-claude-skills-but-they-get-increasingly-more-powerful_qUApfGl0Xgk_20261130.txt
---

# Let a KB-Only Skill Take a Source Name as an Argument to Narrow Answers to One Book

## TL;DR

After restricting a skill to your own knowledge base, add an optional argument that limits it to a single source, so the question is answered only from that book or document.

## Why it matters

Austin Marchese pictures answers as a Venn diagram: the model's full answer is biggest, the KB-only skill shrinks it to your files, and naming one book shrinks it again. He says this restricts context to improve output, which runs against the usual advice to add more context.

## How to apply

Call the skill with the source after its name, the way Austin types his KB answer skill followed by `10x` to answer only from one book (named in the transcript as "10X, not 2X"). Austin does not show how he adapted the skill; one way, which is this lesson's inference, is to have the skill body read `$ARGUMENTS` as the name of one source file or folder in your raw or wiki store and say 'when a source is given, answer only from that source'.

Checked: The skills docs (code.claude.com/docs/en/skills.md, fetched 2026-12-05) list `$ARGUMENTS` as all arguments passed when invoking a skill, with `$0` or `$ARGUMENTS[0]` for the first, and Claude Code appends them as `ARGUMENTS: <value>` when the body has no placeholder; installed Claude Code is 2.1.337. The skill's name is garbled in the transcript (typed as /kbanser).

## Related

[[scope-a-skill-to-answer-only-from-your-knowledge-base]], [[give-a-reusable-sub-skill-a-mode-argument]]
