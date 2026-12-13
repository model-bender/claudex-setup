---
id: list-each-http-hooks-host-in-sandbox-network-alloweddomains-when-the-sandbox-is-on-behind-a
created: 2026-12-13
status: active
supersedes: null
category: hooks
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# List each HTTP hook's host in sandbox.network.allowedDomains when the sandbox is on behind a proxy

## TL;DR

HTTP hooks that worked behind a proxy can start failing with the sandbox on until their hosts are allowed.

## Why it matters

A silently failing guard or logging hook is the worst failure mode.

## How to apply

Add each hook URL host to `sandbox.network.allowedDomains`, then fire one hook to confirm.

Checked: Behavioural; setting name appears in the 2.1.339 and runner notes.

> "Changed how HTTP hooks are sent behind a company proxy with the Bash sandbox on; list each hook's host in `sandbox.network.allowedDomains`", Claude Code CHANGELOG 2.1.339

## Related

[[sandbox-plus-http-proxy-domain-allowlist-for-skip-permissions]]
