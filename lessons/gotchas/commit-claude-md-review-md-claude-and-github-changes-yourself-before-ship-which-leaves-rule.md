---
id: commit-claude-md-review-md-claude-and-github-changes-yourself-before-ship-which-leaves-rule
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Commit CLAUDE.md, REVIEW.md, .claude/ and .github/ changes yourself before /ship, which leaves rule files out

## TL;DR

/ship skips secret-looking files and anything that sets the rules, so a PR that changes config or instruction files needs those commits made by hand first.

## Why it matters

A change that touches a skill, a hook, a workflow file or CLAUDE.md would otherwise open as a PR missing half its diff. The watch's own later commits leave the same files out.

## How to apply

When the diff includes rule files, commit them manually, then run /ship for the rest. The post repeats this at the end: do the commit yourself when adding a rule to CLAUDE.md, REVIEW.md or a skill.

Checked: Docs page ship-command confirms secrets are matched by file name. The rule-file exclusion was read in the post only; `/ship` and `REVIEW.md` strings are present in the 2.1.337 binary, the exclusion list itself was not located in the docs.

> "The command will not commit changes that touch files with names that look like secrets, or files that set rules, like `CLAUDE.md`, `REVIEW.md`, or anything in the `.claude/` or `.github/` directories.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes]]
