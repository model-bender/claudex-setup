---
id: generate-a-property-catalog-with-the-antithesis-research-skill-before-asking-an-agent-to
created: 2026-12-20
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://ghuntley.com/agony/
---

# Generate a property catalog with the antithesis-research skill before asking an agent to write property-based tests

## TL;DR

Have an agent first build a catalog of your codebase's properties (invariants), then write property-based tests from it with the Hegel or Bombadil skill packs.

## Why it matters

The post says models currently write poor properties because an LLM has to infer what matters in your domain, and that a domain expert directing it gets high-value properties (such as a customer only being charged once) instead of many low-value example tests.

## How to apply

The post's prompt: use the antithesis-research skill to generate a property catalog, with as many agents as you like, then create property-based tests with the Hegel skill pack (backend and desktop applications) or the Bombadil skill pack (websites and applications: mobile, desktop and terminal). It also tells the agent not to fix the problems the tests surface but to write one markdown report per issue in faults/<issue-name>.md.

Checked: No mechanism claim verified locally; the skill packs are third-party (antithesishq/antithesis-skills and hegeldev/hegel-skill, named in the post). The prompt above is paraphrased from the post, which was read in full on 2026-12-20.

> "an LLM has to infer what matters in your domain", Geoffrey Huntley

