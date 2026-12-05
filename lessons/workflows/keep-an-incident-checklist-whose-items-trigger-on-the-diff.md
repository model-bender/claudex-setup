---
id: keep-an-incident-checklist-whose-items-trigger-on-the-diff
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - transcripts/ray-amjad/anthropic-says-your-agents-need-a-verification-layer_DNwMbJf5SAI_20261126.txt
  - https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
---

# Keep an incident-derived checklist whose items fire only when the diff matches

## TL;DR

Turn past incidents into a reliability checklist where each item has a trigger, and have Claude run an item's extra verification only when the diff matches its trigger.

## Why it matters

The Claude Code team keeps 39 such items, each with a trigger that can be read from a diff, a check, and the incidents or PRs behind it. The article's example is '--resume loads old transcripts': when session storage or message types change, the check asks whether a new field loads safely, since older transcripts will not have it. The speaker tells it as an incident where a storage change broke resuming a session, after which any such change makes Claude try a resume. Triggers keep the cost down because not every item runs every time: the article says a diff usually matches 3 to 10 of them.

## How to apply

For each incident, add an entry: trigger (what kind of change), check (what to verify) and, as the article's items have, the incident or PR behind it. Instruct the verifier to read the diff, match triggers and run only the matching checks. The speaker's own entry: any change to the video player gets a Playwright WebKit pass.

Checked: `claude --resume` confirmed in `claude --help` on 2.1.337 (the transcript's 'cloud-res' is `claude --resume`). The 39 items, their three parts, the `--resume` example and the 3 to 10 figure were confirmed in the article itself, 'How the Claude Code team thinks about verification' (https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/, fetched 2026-12-05). The article does not describe the incident behind the `--resume` item; that part is the speaker's account.

