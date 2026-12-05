---
id: write-pr-house-rules-in-claude-skills-steward-skill-md-so-ship-steward-and-pr-steward-all
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Write PR house rules in .claude/skills/steward/SKILL.md so /ship, /steward and PR Steward all follow them

## TL;DR

One skill file holds how PRs in this repo should be looked after (regenerate the lockfile, re-run the known flaky check once, leave API design comments to the author).

## Why it matters

Without it the watch rediscovers repo quirks on every PR. The local watch reads the file from your working directory and the cloud PR Steward reads it from the default branch, so the same file serves both.

## How to apply

Create `.claude/skills/steward/SKILL.md` with frontmatter `user-invocable: false` and `disable-model-invocation: true` (keeps it out of the / menu and out of the skills Claude picks itself) and a short bullet list of house rules. Review changes to it as carefully as CI changes: anyone who can merge can edit it.

Checked: Docs page ship-command: "To tell Claude how to look after pull requests in a repository, save a file at `.claude/skills/steward/SKILL.md` in the repository's top folder. PR Steward reads the same file". `skills/steward` (2 lines), `/steward` (59 lines) and `disable-model-invocation` (17 lines) present in the 2.1.337 binary.

> "The local watch reads the `.claude/skills/steward/SKILL.md` file from your working directory.", Addy Osmani (claude.dev blog, Claude Code team)

