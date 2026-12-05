---
id: install-an-artifact-as-a-standalone-desktop-app-from-the-share-menu
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/tristen-o-brien/claude-just-dropped-custom-apps-master-it-in-7-minutes_A1ZZhWidkt0_20261129.txt
  - transcripts/nate-herk-ai-automation/claude-artifacts-just-got-a-huge-upgrade_O_-QoxNBDX0_20261126.txt
---

# Install an artifact as its own desktop app with 'Install as app'

## TL;DR

In the Claude desktop app, an artifact can be installed as its own program with its own icon and window: open the Share menu and choose Install as app. Test it as an artifact first.

## Why it matters

Until now an artifact had to be reopened inside Claude each time. An installed app opens like any other program, with nothing to package and no API key or separate login.

## How to apply

Update the Claude desktop app, have Claude build the artifact, test it, then Share, Install as app, Install. This is a Claude desktop app feature, not a Claude Code CLI command.

Checked: Checked against the live support article support.claude.com/en/articles/18516354-install-an-artifact-as-an-app (fetched 2026-12-05). Confirms 'Install as app' under Share and in the artifact's title menu, in beta, needing Claude for Mac or Windows 6.28899.0 or later (Linux 18.19841.1 or later, which the transcript does not mention). Plans: Free, Pro, Max, Ultra, Team, Enterprise; on Enterprise it is off until an owner enables it. Artifacts made from a template (Docs, Slides, Sheets) cannot be installed. The string is not in the Claude Code 2.1.337 binary.

