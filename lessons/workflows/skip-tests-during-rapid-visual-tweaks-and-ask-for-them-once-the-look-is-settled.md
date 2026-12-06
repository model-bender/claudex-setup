---
id: skip-tests-during-rapid-visual-tweaks-and-ask-for-them-once-the-look-is-settled
created: 2026-12-06
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast
---

# Tell the agent to skip tests and builds during rapid visual tweaks, then ask for tests once the look is settled

## TL;DR

While you are eyeballing small UI changes in a live preview, you are the verifier, so have the agent only make the code edit, and ask for tests and the full checks once the design is settled.

## Why it matters

A test or build run after every color or spacing tweak turns a seconds-long loop into minutes and breaks the back and forth. Verification moves to the end of the exploration, it is not dropped.

## How to apply

Open the loop with an instruction like "only edit the code, do not run tests or builds, I will check the browser". When you are happy with the result, send one message asking for the relevant tests plus the usual lint, build and test run before you commit.

Checked: No mechanism claim (prompting pattern).

> "For small visual edits, I tell Codex to focus on the code changes while I check the result in the browser. Once I’m happy, I ask it to write the relevant tests and run the additional checks.", Dominik Kundel

