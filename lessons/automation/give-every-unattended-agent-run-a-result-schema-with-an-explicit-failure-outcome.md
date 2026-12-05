---
id: give-every-unattended-agent-run-a-result-schema-with-an-explicit-failure-outcome
created: 2026-12-05
status: active
supersedes: null
category: automation
tool: [claude-code, codex]
source_type: post
sources:
  - https://openai.com/business/customer-stories/ifood
---

# Give Every Unattended Agent Run a Result Schema With an Explicit Failure Outcome

## TL;DR

iFood runs agent tasks across 15,000 repositories and decides whether each one did its job by forcing the session result into a predefined contract that has a slot for failure as well as success.

## Why it matters

At fleet scale nobody reads transcripts, and a free-text final message cannot be branched on. A schema that only describes success leaves a failed run with nothing valid to return, so it surfaces as a parse error or a made-up pass.

## How to apply

Write the schema with a status field that includes the negative cases (not done, blocked, nothing to change) plus the outputs you need, pass it with `codex exec --output-schema <FILE>` or `claude -p --json-schema <schema>`, and have the calling script branch on the status.

Checked: `codex exec --help` on 0.174.0 lists `--output-schema <FILE>` ("Path to a JSON Schema file describing the model's final response shape"); `claude --help` on the installed build lists `--json-schema <schema>` (print mode only). The iFood platform itself uses the API's Structured Outputs after the session, not these flags.

> "This helps reduce uncertainty and ensures we can always get a response from the agent’s session, whether positive or negative.", OpenAI customer story (Victor Coelho, iFood)

