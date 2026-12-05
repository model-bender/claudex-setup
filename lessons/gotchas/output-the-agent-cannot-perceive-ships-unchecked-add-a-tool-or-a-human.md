---
id: output-the-agent-cannot-perceive-ships-unchecked-add-a-tool-or-a-human
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-gave-claude-100-real-freelance-jobs-it-earned-12-564_T8IReVFl-lM_20261130.txt
---

# Add a tool or a human check for any output the agent cannot perceive, such as audio

## TL;DR

Claude will generate audio in code and ship it without anyone hearing it. For output in a modality it cannot perceive, add a tool that lets it inspect the result or review it yourself.

## Why it matters

The evidence is the speaker's experiment, not real client work: 100 real job postings, one Claude doing each job and a second Claude playing a picky client, with nobody actually hired. Both music jobs scored zero. For a $52 piano backing track Claude built the piano in code and delivered MIDI files and a chord chart, but 'nobody listened to the track before it went out to the client'; the client Claude, which was able to inspect the audio tracks, called it a computer synthesized piano. For a $262 sea shanty that asked for real instruments, Claude built an accordion, a fiddle and a tin whistle in code and 'once again, it never heard a single note'; it was the only job of the 100 rejected outright. The speaker's summary is that music fell apart 'because it couldn't hear unless we did some, you know, special tool addition to it'.

## How to apply

Before delegating audio (or similar) work, either give the agent a tool that analyses the rendered output or put a human listen in the loop before delivery. The speaker names the gap but no specific tool; the two options are this lesson's inference from that remark and from the reviewing Claude catching the problem once it could inspect the audio.

Checked: No mechanism named. Transcript only; the job outcomes are the speaker's report of a simulated experiment.

## Related

[[build-a-cli-to-expose-a-signal-the-agent-keeps-failing-to-verify]]
