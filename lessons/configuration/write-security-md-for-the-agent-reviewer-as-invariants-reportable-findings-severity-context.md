---
id: write-security-md-for-the-agent-reviewer-as-invariants-reportable-findings-severity-context
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# Write SECURITY.md for the Agent Reviewer as Invariants, Reportable Findings, Severity Context and Out of Scope

## TL;DR

Keep three files apart: AGENTS.md for shared engineering instructions, a threat model for what the system is, and SECURITY.md for how findings should be judged, with sections for security invariants, reportable findings, severity context and out of scope.

## Why it matters

A reviewer told only to find vulnerabilities reports by its own idea of severity and scope. Stated invariants ("Every billing mutation must be authorized for the active tenant.") give it something a finding can be tested against, and an out-of-scope list removes a class of noise.

## How to apply

Add a SECURITY.md with those four headings. Write invariants as statements that must stay true, give severity in the product's own terms (for example cross-tenant access is Critical), and list what never ships to production under out of scope.

Checked: No mechanism claim beyond file names; the section headings are copied from the post's example file. The `$define-security-policy` skill the post names for generating it was not run.

> "`SECURITY.md` tells Codex how your organization wants that reality evaluated and reported.", OpenAI developer blog

## Related

[[code-review-rules-section-in-agents-md]]
