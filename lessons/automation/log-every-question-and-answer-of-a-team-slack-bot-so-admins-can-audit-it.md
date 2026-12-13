---
id: log-every-question-and-answer-of-a-team-slack-bot-so-admins-can-audit-it
created: 2026-12-13
status: active
supersedes: null
category: automation
tool: claude-code
sources:
  - transcripts/austin-marchese/stop-watching-tutorials-build-these-5-projects-to-10x-your-claude-setup_OopVmTQMh_s_20261211.txt
---

# Log every question and answer of a team Slack bot built on Claude so an admin can audit it

## TL;DR

When you build an ask-person Slack bot, store each question and its answer where an admin can read them, and make it answer "I do not know" when the context lacks the answer.

## Why it matters

Austin Marchese says without a log there is no effective way to audit the bot's responses, and he notes Anthropic built the same thing with Claude Tag.

## How to apply

In the build prompt, require a log of questions and answers visible to admins, plus a fallback reply of not knowing when the supplied context has no answer. Review the log to check answers go in the right direction.

Checked: No mechanism claim; Claude Tag logging was not checked.

