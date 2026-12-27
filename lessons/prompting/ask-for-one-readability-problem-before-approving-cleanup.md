---
id: ask-for-one-readability-problem-before-approving-cleanup
created: 2026-12-27
status: active
supersedes: null
category: prompting
tool: claude-code
source_type: post
sources:
  - https://newsletter.kentbeck.com/p/genie-session-recap-using-googles
---

# Ask for one readability problem before approving cleanup

## TL;DR

Have the agent point to one concrete readability problem before asking for a rewrite.

## Why it matters

Beck's question led to specific nested guards rather than a general discussion of aesthetics.

## How to apply

Ask which code is hardest to read and why. Inspect the identified function before authorizing the cleanup.

> "Rather than having the genie lecture us on aesthetics, we asked: “What’s the ugliest code left in this codebase?”", Kent Beck
