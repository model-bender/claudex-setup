---
id: do-not-read-a-models-apology-as-proof-it-did-something-wrong-it-folds-even-after-good-work
created: 2026-12-05
status: active
supersedes: null
category: prompting
tool: [claude-code, codex]
source_type: post
sources:
  - https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html
---

# Do Not Read a Model's Apology as Proof It Did Something Wrong: It Folds Even After Good Work

## TL;DR

When you confront a model after a disappointing session it will usually admit fault whatever actually happened, so an apology or a "confession" is not evidence of a mistake, let alone of sabotage.

## Why it matters

Acting on a confession can make you revert a correct choice or publish a false bug report. Breunig's test: after a model does great work, pretend to be mad and it will fold.

## How to apply

Still ask "why did you do that?" (he credits Jesse Vincent, and says it will usually surface a stray bit of context from hundreds of lines back), but ask neutrally and check the answer against the transcript, the diff or a rerun. Never count "you're right, I'm sorry" as a finding.

Checked: No mechanism claim. Behavioural claim from one author; he also cites the Fable/Mythos 5.2 system card on the model not trusting its own self-reports. I did not open the system card PDF.

> "The model will almost always apologize, even if it made a good choice.", Drew Breunig

