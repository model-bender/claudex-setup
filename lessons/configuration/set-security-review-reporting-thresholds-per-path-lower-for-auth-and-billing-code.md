---
id: set-security-review-reporting-thresholds-per-path-lower-for-auth-and-billing-code
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: codex
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Set Security Review Reporting Thresholds Per Path, Lower for Auth and Billing Code

## TL;DR

Keep a high repository-wide threshold for automatic reviews (the default posts High and Critical only) and lower it to Low or Medium on the paths that hold authentication, authorization, payments, cryptography, CI workflows or infrastructure.

## Why it matters

One threshold for a whole repository is either too noisy for most of it or too quiet for the few directories where a missed Medium is expensive. The post's rule for the global setting is to pick what "the team is prepared to investigate consistently".

## How to apply

List the sensitive operations, map them to path prefixes with their owners, and add an override per prefix in the repository's Codex Cloud review settings. The post's worked example keeps High globally and sets Low on `superset/security/` and Medium on SQL execution paths.

Checked: The live docs page for Security Review confirms defaults and the feature: automatic reviews report High and Critical, manual ones Medium and up, and "You can change the minimum severity independently for automatic and manual reviews, and add path-based overrides." Settings UI not opened.

> "Path-based reporting overrides the minimum severity published to the GitHub PR.", OpenAI developer blog

## Related

[[review-md-cap-nits-and-list-paths-to-skip]]
