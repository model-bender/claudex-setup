---
id: have-the-agent-check-a-dependency-alert-against-the-resolved-lockfile-version-and
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Have the Agent Check a Dependency Alert Against the Resolved Lockfile Version and Reachability Before You Act on It

## TL;DR

Triage each third-party vulnerability alert by tracing the dependency to the version the lockfile resolves and to where the affected code can run, and record a reason for every alert kept or dismissed.

## Why it matters

An alert names a package, not your exposure. In the post's worked example the advisory's package came in through a docs toolchain and the lockfile already selected the patched version, so the alert did not apply to that revision.

## How to apply

Ask the agent to trace the dependency path, read the resolved version from the lockfile, follow the dev, build and deploy paths to where the affected function could execute, and return a ledger with one validated or not-validated verdict and reason per alert. Close an alert only after matching its reported version against that evidence.

Checked: No mechanism claim; the Codex Security skill the post mentions for this was not run.

> "Before closing a corresponding Dependabot alert, we would reconcile its reported version and revision with this evidence and verify the installed dependency.", OpenAI developer blog
