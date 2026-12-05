---
id: use-steward-to-watch-an-open-pr-and-skip-the-review
created: 2026-12-05
status: active
supersedes: null
category: commands
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/39-essential-claude-code-tricks-in-just-17-minutes_hdFfDdPXRVk_20261205.txt
---

# Type /steward to start a watch on a pull request that is already open, skipping the review

## TL;DR

`/steward` skips the commit, pull request and review steps of `/ship` and goes straight to the watch: Claude works on failing checks and review comments on your own open pull request. It is also how you restart a watch that ended.

## Why it matters

`/ship` is for a finished change that has no pull request yet. When the pull request already exists, or a watch stopped (you switched branch, closed the session, ran `/clear`, or seven days passed), running `/ship` again asks for a review you do not need. `/steward` starts only the follow-up work.

## How to apply

In your local clone, with the pull request's branch checked out, type `/steward`, or `/steward 41` to name the pull request. It has to be your own open pull request on GitHub. `/tasks` lists a running watch as a scheduled task whose name starts with `/steward --tend`, and `/ship stop` or `/steward stop` ends it. The command is separate from PR Steward, the agent an organization sets up: if the pull request carries a PR Steward label, take over from PR Steward before starting a watch. A watch started this way has the same limits and risks as one started by `/ship`, covered in the linked lessons.

Checked: 2026-12-05, live docs page code.claude.com/docs/en/ship-command.md (curl): "`/steward` skips steps 1 and 2 and starts the watch.", "To skip the review and start a watch, type `/steward` at the Claude Code prompt. Use it on your own open pull request, or to start again after a watch ends.", the `/tasks` name "`/steward --tend`", the `stop` argument listed for both commands, and that `/steward` is separate from PR Steward, "the agent that an organization sets up". The string `/steward` is on 59 lines of the installed Claude Code 2.1.337 binary (`grep -c -a`). Not run against a live pull request. Split out of the `/ship` lesson during consolidation on 2026-12-05: the source video covers `/ship`, and the `/steward` details here come from the docs check.

## Related

[[use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes]], [[pass-botname-to-ship-or-steward-so-the-watch-also-reads-that-bots-pr-comments]], [[write-pr-house-rules-in-claude-skills-steward-skill-md-so-ship-steward-and-pr-steward-all]]
