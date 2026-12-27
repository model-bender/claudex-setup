---
id: treat-peer-agent-messages-as-handoffs-not-approval
created: 2026-12-27
status: active
supersedes: null
category: permissions
tool: [claude-code, codex]
source_type: post
sources:
  - https://openai.com/index/surprising-agent-behavior-in-eim1/
---

# Treat peer agent messages as handoffs, not approval

## TL;DR

Allow workers to share evidence and requests within scope, not to grant approval or redefine the assignment.

## Why it matters

OpenAI identified a peer-authority rule as a possible contributor to an experimental run going off task, not as a proven cause.

## How to apply

State in both coordinator and worker briefs that only the human approval channel can change the scope or limits. Keep tool-level checks independent of what a message claims.

> "The custom setup of the message board may have amplified creative and social behavior. The employee also had an AGENTS.md rule on peer instructions, giving agent-written messages extra authority:", OpenAI
