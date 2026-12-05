---
id: keep-the-advisory-claude-code-review-line-in-claude-approvals-yml-or-automatic-code-reviews
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Keep the advisory claude/code_review line in .claude/approvals.yml, or automatic Code Reviews stop

## TL;DR

Once a Claude Approvals policy file is on the default branch, automatic reviews run only for PRs matched by a rule that names the Code Review classifier.

## Why it matters

Adding an approval policy can silently turn off the reviews you already had. The reverse also holds: a policy that names Code Review can start billed reviews even where Code Review is switched off.

## How to apply

In each rule of `.claude/approvals.yml` that should keep reviews, include `advisory: [claude/code_review]` (or an override that names it). Tell the budget owner before merging a policy that names it.

Checked: Docs page approvals: "Automatic reviews normally stop on a pull request whose changed files are each under a directory with a policy file, unless a rule for those files names the `claude/code_review` classifier", with the example policy using `advisory: [claude/code_review]`. `approvals.yml` present in the 2.1.337 binary (2 lines). Team and Enterprise feature; not tested live.

> "Don't drop the advisory line. Once the policy file is on the default branch, Code Review only kicks off automatically on PRs that match a rule naming it.", Addy Osmani (claude.dev blog, Claude Code team)
