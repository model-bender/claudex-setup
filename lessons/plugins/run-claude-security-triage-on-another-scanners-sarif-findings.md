---
id: run-claude-security-triage-on-another-scanners-sarif-findings
created: 2026-12-05
status: active
supersedes: null
category: plugins
tool: claude-code
source_type: post
sources:
  - https://x.com/ClaudeDevs/status/2127487264725094540
---

# Run /claude-security triage on another scanner's SARIF file to see which findings hold up

## TL;DR

`/claude-security triage results.sarif` checks each finding in a SARIF 2.1.0 file from another scanner, or in the folder of an earlier Claude Security scan, against your code and reports which ones are valid and which it rejects.

## Why it matters

A scanner's list is mostly noise until someone checks each finding against the code. Triage does that pass on a list you already have, without a new full scan, and writes the verdicts back as SARIF so other tools can read them.

## How to apply

Start Claude Code in the directory that the findings' file paths are relative to, usually the repository root, and run `/claude-security triage <path to the list>`. Read `FINDINGS-TRIAGE.md` in the new `CLAUDE-SECURITY-<timestamp>/` folder, and check its Not validated section yourself: the docs say the triage is more likely to reject a real finding that the list describes in only a few words. `FINDINGS-TRIAGE.sarif` beside the report is your list with the verdicts added. Triage only a list from a source you trust. If you want patches afterwards, leave nothing uncommitted or untracked but the list itself, and accept the offer at the end of the triage.

Checked: 2026-12-05, live docs page code.claude.com/docs/en/claude-security.md (curl), section "Triage findings you already have": "The list can be a SARIF 2.1.0 file from another scanner, or the `CLAUDE-SECURITY-<timestamp>/` directory of an earlier scan. Triage only a list from a source that you trust.", the command `/claude-security triage results.sarif`, and the report, Not validated and patch details above. The plugin was not installed or run here. Split out of the GitHub Action lesson during consolidation on 2026-12-05; the details come from the docs page, not from the post.

## Related

[[give-the-claude-security-github-action-an-api-key-or-provider-credential-it-cannot-sign-in]], [[run-claude-security-plugin-before-handover]]
