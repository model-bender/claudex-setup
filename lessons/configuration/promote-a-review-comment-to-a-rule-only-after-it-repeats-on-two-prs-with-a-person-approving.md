---
id: promote-a-review-comment-to-a-rule-only-after-it-repeats-on-two-prs-with-a-person-approving
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
  - transcripts/john-kim/how-anthropic-engineers-review-ai-code_4m8mq42M_3E_20261103.txt
---

# Promote a review comment to a rule only after it repeats on two PRs, with a person approving the rule PR

## TL;DR

When the same human review comment keeps coming up, write it into REVIEW.md or CLAUDE.md so the automated reviewer checks it. The Claude Code team's bar for adding one is two occurrences plus human sign-off, and rules get deleted as needed.

## Why it matters

A rule converts recurring human attention into an automated check. Elevating every comment, though, bloats the rule files until the reviewer and the agent stop weighting them. A fixed bar keeps the files short and gives a reason to say no.

## How to apply

Note a repeated comment the first time and write the rule on the second PR. Put a review-only rule under an 'Always check' heading in the root `REVIEW.md`, which the managed Code Review service reads and which a local `/code-review` also follows since Claude Code 2.1.333 (from the default branch). Put a rule that should also guide the agent while it writes code in CLAUDE.md. Have a person approve that PR. Prune rules that no longer fire.

Checked: No mechanism claim for the two-PR bar. Corrected 2026-12-05 during consolidation: this lesson, and the 2026-11-22 lesson on moving repeated review comments into REVIEW.md that was merged into it, both said a local `/code-review` does not read REVIEW.md. The Claude Code changelog (raw file, curl 2026-12-05) says otherwise at 2.1.333, "Added REVIEW.md support to `/code-review`: local reviews now follow the root REVIEW.md on your repository's default branch", and the installed 2.1.337 binary carries the matching review prompt string "Start a session there to follow a REVIEW.md on its default branch". The docs page code-review-local.md still said "It doesn't read `REVIEW.md`" when fetched the same day, so the docs lag the binary; see the linked lesson on local reviews.

> "On our team, we have a principle that a pattern has to be repeated on at least 2 PRs to be considered for a rule.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[local-code-review-now-follows-review-md-root-and-folder-level]], [[fix-a-recurring-review-finding-at-its-source-not-per-pr]], [[tag-claude-on-prs-to-update-claude-md]]
