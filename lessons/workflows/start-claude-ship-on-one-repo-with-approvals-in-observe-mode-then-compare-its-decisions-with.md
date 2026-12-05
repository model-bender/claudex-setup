---
id: start-claude-ship-on-one-repo-with-approvals-in-observe-mode-then-compare-its-decisions-with
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://x.com/bcherny/status/2124961488691740941
---

# Start Claude Ship on one repo with Approvals in observe mode, then compare its decisions with your reviewers before enforcing

## TL;DR

Put `mode: observe` in the approval policy so the Claude Approvals check only reports what it would have decided, and treat that log as data.

## Why it matters

Observe mode shows false approvals before they can merge anything. The guide adds that it only pays off if someone reads it: after a week or two, compare merged PRs with what reviewers actually did, and fix every "would approve, reviewer asked for changes" case before relaxing any rule.

## How to apply

Ask an admin for one repo, protect its default branch, add `.claude/approvals.yml` with `mode: observe`, and review the check's decisions after one to two weeks. Reviews and classifier runs are billed in observe mode too.

Checked: Docs page approvals: "`mode: observe`: starts the policy in observe mode", "A title that starts with (observe mode) means that the policy wasn't enforced when the check ran", and "Reviews and classifier runs are billed in observe mode". The launch article (claude.com/resources/articles/introducing-claude-ship, 2026-11-23) recommends "enabling this first in observe-only mode". Tweet text and date read on the nitter mirror. Team and Enterprise feature; not tested live.

> "I’d start with one repo and run Approvals in observe mode until you trust it.", Boris Cherny

## Related

[[run-new-loops-in-training-mode-first]]
