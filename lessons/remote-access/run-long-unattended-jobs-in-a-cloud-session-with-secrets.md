---
id: run-long-unattended-jobs-in-a-cloud-session-with-secrets
created: 2026-12-05
status: active
supersedes: null
category: remote-access
tool: claude-code
sources:
  - transcripts/simon-scrapes/anthropic-just-rewrote-the-claude-rulebook_BO23yu3MjWs_20261205.txt
---

# Move long unattended jobs into a cloud session and give API keys as secrets

## TL;DR

A cloud session runs on its own machine with a fresh copy of the project, so the keys on your computer are not there to leak. Add any API key the job needs as a secret it can use without seeing, and limit the sites it can reach.

## Why it matters

The local sandbox does not cover connectors and hooks, so a long job running without you still has your whole machine behind it. In a cloud session the credentials are absent instead of merely guarded.

## How to apply

The video names no command, so the steps here come from the docs check. Start one with `claude --cloud "<task>"` or from claude.ai/code. In the cloud environment, add the key under network secrets with the hosts it applies to, and keep network access at Limited with only the extra domains the job needs. Corrections from the docs: the cloud VM normally clones the GitHub remote at your current branch, not your local folder, so push first (with no git remote, or without the Claude GitHub App on the repository, Claude Code uploads a bundle of the local repository instead, uncommitted changes to tracked files included); and a network secret is attached by Anthropic's agent proxy after the request leaves the VM, so the key itself never enters it. Network secrets need an Anthropic-hosted environment on a Pro, Max, Ultra, Team or Enterprise plan. Plain environment variables in the environment are readable by any command the session runs, so they do not give the 'use without seeing' property.

Checked: Live docs at code.claude.com/docs/en (fetched with curl 2026-12-05), claude-code-on-the-web.md (--cloud clones the GitHub remote at the current branch, or uploads a local bundle when there is no remote or no Claude GitHub App) and cloud-environments.md ('Set environment variables', 'Add network secrets', Limited network access as the starting level); `claude --help` on installed Claude Code 2.1.337 lists --cloud.

## Related

[[start-a-cloud-session-from-the-terminal-with-claude-cloud-flag]]
