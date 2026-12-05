---
id: give-the-claude-security-github-action-an-api-key-or-provider-credential-it-cannot-sign-in
created: 2026-12-05
status: active
supersedes: null
category: plugins
tool: claude-code
source_type: post
sources:
  - https://x.com/ClaudeDevs/status/2127487264725094540
---

# Give the Claude Security GitHub Action an API key or provider credential: it cannot sign in with a subscription

## TL;DR

The Claude Security plugin now runs as a GitHub Actions job that reviews PRs for vulnerabilities and can block the merge, billed to the API or cloud-provider account behind the job's credential.

## Why it matters

A Pro or Max subscriber who scans locally for free within plan limits will hit a wall, or an unplanned API bill, when moving the same scan into CI.

## How to apply

Install with `/plugin install claude-security@claude-plugins-official`, keep local scans for subscription use, and only wire the GitHub Action where an Anthropic API key or third-party provider credential and a token budget exist. `/claude-security triage results.sarif` validates another scanner's SARIF findings.

Checked: Docs page claude-security: "The job needs a GitHub-hosted Linux runner on GitHub.com, and Anthropic API access or a third-party provider, because it can't sign in with a paid plan", and "a scan in GitHub Actions counts toward the account that owns the job's model credential". `claude-security` present in the 2.1.337 binary (9 lines). Tweet read on the nitter mirror.

> "Scans can use a lot of tokens, and the GitHub Action doesn't support subscription sign-in.", ClaudeDevs (Anthropic's developer account, reposted by the Claude Code team)

## Related

[[run-claude-security-plugin-before-handover]], [[run-claude-security-triage-on-another-scanners-sarif-findings]]
