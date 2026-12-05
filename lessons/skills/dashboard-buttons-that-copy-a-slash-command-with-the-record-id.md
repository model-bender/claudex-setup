---
id: dashboard-buttons-that-copy-a-slash-command-with-the-record-id
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/jono-catliff/upwork-just-got-10x-easier-thanks-to-claude-code-free-agent_IxUKbs-VF2g_20261130.txt
---

# Put a button on each dashboard row that copies a ready slash-command prompt with the record's ID

## TL;DR

A Claude-built dashboard can give each row or tile a button per skill that copies '/skill-name <record id>' to paste into Claude Code, so the skill knows exactly which record to act on.

## Why it matters

In Jono Catliff's Upwork dashboard, each job in the list has a proposal button that copies the proposal skill plus an ID for that job (he calls it the client ID), and each lead tile on the pipeline board has a message button that copies the messaging skill plus the person's ID. With the ID in the prompt, Claude reads the right conversation and drafts for the right lead without being told in prose.

## How to apply

Ask Claude to build the dashboard with a per-row button per skill that writes '/<skill> <id>' to the clipboard. Paste it into Claude Code. The skill should read the record by ID, draft its output, and either apply it or return options for you to paste.

Checked: 2026-12-05 against the Claude Code skills docs page (curl): text typed after a skill's slash command reaches the skill as arguments, through `$ARGUMENTS` or `$0`, `$1` placeholders, and is appended as `ARGUMENTS: <value>` when the skill has no placeholder. The dashboard itself is the presenter's build. Dedupe found the artifact copy-changes-button lesson, which returns feedback text rather than invoking a skill on an ID.

## Related

[[artifact-with-inline-editing-and-a-copy-changes-button-for-feedback]]
