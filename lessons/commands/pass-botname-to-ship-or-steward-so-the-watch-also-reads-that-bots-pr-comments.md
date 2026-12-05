---
id: pass-botname-to-ship-or-steward-so-the-watch-also-reads-that-bots-pr-comments
created: 2026-12-05
status: active
supersedes: null
category: commands
tool: claude-code
source_type: post
sources:
  - https://claude.dev/blog/the-work-after-you-open-a-pr/
---

# Pass +botname to /ship or /steward so the watch also reads that bot's PR comments

## TL;DR

By default the watch reads comments from you, people with write access and the Claude GitHub App; `/ship +my-lint-bot` adds another bot.

## Why it matters

Comments from a lint, coverage or security bot are otherwise ignored by the watch, so those findings wait for you.

## How to apply

Run `/ship +my-lint-bot` (or `/steward 41 +my-lint-bot`). The bot's comments are treated as assertions to check against the code, not as instructions.

Checked: `+name` string present in the 2.1.337 binary (6 lines); the argument forms `/ship high`, `/ship 41`, `/ship stop` were read in the post, and the docs page was not searched for `+name` specifically.

> "You can specify additional bots in the form `+name`.", Addy Osmani (claude.dev blog, Claude Code team)

## Related

[[use-ship-to-take-a-finished-change-through-pr-review-and-check-fixes]]
