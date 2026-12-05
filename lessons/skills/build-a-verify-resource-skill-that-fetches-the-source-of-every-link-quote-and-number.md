---
id: build-a-verify-resource-skill-that-fetches-the-source-of-every-link-quote-and-number
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/austin-marchese/7-claude-skills-but-they-get-increasingly-more-powerful_qUApfGl0Xgk_20261130.txt
---

# Build a verify skill that fetches the source behind every link, quote and number and marks each pass or fail

## TL;DR

Before trusting researched output, run a skill that takes every link, quote and number, fetches the exact source and marks it pass or fail.

## Why it matters

Research output often carries a broken link or a quote that was never said. The speaker used to have a human check this and now has Claude do it: links are checked to load, quotes are pulled from the source, and external context is traced to its original.

## How to apply

In the skill: extract each link, quote, number and externally sourced claim from the output, fetch its source, compare, and report a pass or fail per item with anything unverified flagged. The speaker calls one detail the most important: the skill launches a separate subagent to do the review, so the check starts from a fresh context window instead of the session that produced the output grading its own work. The speaker also suggests adding whatever you check by hand before sending (a price against the pricing sheet, a date against the calendar) and doing each check in code where it can be.

Checked: No mechanism named. Transcript only.

## Related

[[fact-verification-table-for-claude-claims]], [[use-a-script-not-the-model-for-yes-or-no-checks-inside-a-skill]]
