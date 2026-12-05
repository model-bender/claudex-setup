---
id: do-not-rely-on-a-read-env-deny-rule-alone-since-secrets-still-reach-the-transcript-through
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: post
sources:
  - https://www.reddit.com/r/ClaudeCode/comments/1y0w6wy/agent_transcripts_are_the_new_env/19swuolgw63d0/
---

# Do not rely on a Read(.env) deny rule alone, since secrets still reach the transcript through command output

## TL;DR

A permission deny on .env files blocks the Read tool only, so env dumps, verbose curl and stack traces can still put the secret in the session transcript.

## Why it matters

The deny rule feels like full protection but secrets also flow out through Bash output, which is a separate path. The commenter keeps secrets in a RAM-only file the scripts read themselves, so the agent only sees the path.

## How to apply

Keep secrets out of the agent's environment and have scripts read them from a file the agent never opens; also grep ~/.claude/projects for your key prefixes now and then.

Checked: No mechanism claim beyond Read denies covering file reads; not tested here.

> "the deny on .env only covers file reads tho. the value still lands in the transcript through command output: env, curl -v, a stack trace that prints the auth header.", u/OddPlankton9604 on r/ClaudeCode

## Related

[[deny-list-test-if-claude-gets-this-wrong-once-can-i-take-it-back]]
