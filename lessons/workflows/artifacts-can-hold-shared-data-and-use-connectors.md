---
id: artifacts-can-hold-shared-data-and-use-connectors
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/claude-artifacts-just-got-a-huge-upgrade_O_-QoxNBDX0_20261126.txt
---

# Use an artifact's shared storage and connectors for team trackers

## TL;DR

An artifact can store data so everyone on a tracker or sign-up sheet sees the same thing, and it can read from and write to apps connected to Claude, such as Asana, Google Calendar or Slack.

## Why it matters

That makes a page a small working tool, not a static output. The speaker's example: an ops teammate built cybersecurity training as an artifact, with a view of who completed it and how well they did, without being a developer.

## How to apply

Ask for a shared artifact with stored data and name the connector it should use. From the docs (this lesson's addition): storage and connectors in artifacts need a Pro, Max, Ultra, Team or Enterprise plan. Storage is either personal or shared, and whoever builds the artifact decides which, so ask for shared storage by name. Connector calls from a shared page run through each viewer's own connected account, so viewers need the connector too, and two people can see different data. A connector-backed page can be shared within your organisation or by public link, but the connector parts do not run for someone outside the organisation or not signed in, who can read stored data after signing in but cannot change it.

Checked: Shared storage and the Asana, Google Calendar and Slack examples confirmed in the support article https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them (fetched 2026-12-05): 'Shared storage: Everyone sees and works with the same data'. Connector behaviour confirmed at https://code.claude.com/docs/en/artifacts.md (fetched 2026-12-05): 'Each viewer uses their own connectors' and 'You can share a connector-backed page within your organization or publicly, as your plan and organization settings allow'. That second line contradicts the older lesson linked below, which says a connector-backed artifact cannot be shared. The training example is the speaker's report.

