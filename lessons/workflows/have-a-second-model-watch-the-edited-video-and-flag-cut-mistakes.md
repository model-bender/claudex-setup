---
id: have-a-second-model-watch-the-edited-video-and-flag-cut-mistakes
created: 2026-12-13
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/jono-catliff/claude-code-video-editing-automate-everything-100-free_puItPghfkuQ_20261206.txt
---

# Plug Gemini into a video-editing run to audit the cut before Claude returns it

## TL;DR

Add a Gemini API key so a second model watches the edited video and flags a word cut out by mistake, a long pause or a repeated sentence, then Claude re-edits before handing the file back.

## Why it matters

Jono Catliff describes this as an optional extra he only outlined, not a setup he built on camera.

## How to apply

Grab a Google Gemini API key, give it to Claude Code, and prompt it to send each rendered cut to Gemini for review and fix the flagged problems before returning it. This lesson's inference: the key is passed through the environment or config as for any API the agent calls.

Checked: No Claude Code setting claimed. The Gemini audit was only described at a high level in the transcript.

## Related

[[verify-the-exported-file-by-frames-and-retranscription]]
