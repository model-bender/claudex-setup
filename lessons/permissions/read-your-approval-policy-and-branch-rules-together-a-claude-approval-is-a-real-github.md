---
id: read-your-approval-policy-and-branch-rules-together-a-claude-approval-is-a-real-github
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Read your approval policy and branch rules together: a Claude approval is a real GitHub approval and can fill a one-approval ruleset alone

## TL;DR

With Claude Approvals enforcing, a ruleset that asks for one approval can be met by Claude, and with auto-merge on a PR can merge with nobody acting.

## Why it matters

The policy file and the GitHub ruleset are evaluated separately, so each can look safe on its own while the pair lets a change through unreviewed.

## How to apply

For paths that must have a second person (auth, billing, CI), add a rule with no `if` or `override`, `claude: comments`, and seats restricted to humans other than the PR authors, with `nested: inherit`. Decide per path whether an author-only merge under auto-merge is acceptable and write it down.

Checked: Docs page approvals: "With `seats: 0`, a pull request can merge without any human review" and "To require approval from a person other than the authors, add a policy rule that excludes authors". The one-approval ruleset statement was read in the post only. Overlaps in principle with the existing lesson, but this is the specific Claude Approvals mechanism.

> "One thing to know before you enforce: Claude's approvals count as real approvals on GitHub. If a ruleset only needs one approval, Claude's can be enough on its own.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[never-count-an-agent-approval-and-dismiss-approvals-on-new-commits]]
