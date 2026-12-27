---
id: test-voice-corrections-by-reading-back-saved-state
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/mark-kashef/this-lets-you-run-chatgpt-skydive-with-any-model_nuDQ-xR0nLY_20261220.txt
---

# Test a voice correction by reading back saved state

## TL;DR

Have the agent play a caller who changes a request mid-sentence, then ask the app what it saved.

## Why it matters

Kashef's reminder example changes the time from tomorrow to Friday at noon. Reading back the saved time checks more than whether the utterance was heard.

## How to apply

Feed a synthetic utterance through the app's microphone, changing one value partway through. Ask the app to read the result back and compare it with the correction.
