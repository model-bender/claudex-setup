---
id: as-an-experiment-cap-agent-turn-length-and-have-it-stop-and-ask-for-help-past-the-cap
created: 2026-12-13
status: active
supersedes: null
category: prompting
tool: [claude-code, codex]
source_type: post
sources:
  - https://newsletter.kentbeck.com/p/human-need-flow
---

# As an experiment, cap the agent's turn length and have it stop, discard the partial work and ask for help past the cap

## TL;DR

Kent Beck suggests telling the agent never to take a turn longer than a set limit and, if it goes over, to stop, throw away the partial work and ask for help, so long turns stop costing the human's train of thought.

## Why it matters

Long 'this is taking a long time' turns break a human's flow, and a cap turns an overrun into a question instead of a wait. Beck offers it as something to experiment with, alongside tracking the turn-length distribution and question quality as baselines rather than targets.

## How to apply

Add the cap to the prompt or instruction file for interactive work, choosing the limit from the observed turn-length distribution. Then watch whether the share of the agent's questions worth asking holds up, since shorter turns bought with trivial questions defeat the purpose.

Checked: No mechanism claim. The quote is verbatim as recorded in the parent's How; its 'me' is the source's prompt wording, not lesson prose.

> ""Never take a turn longer than X. If you exceed X, stop, discard any partial work, and ask me for help.", Kent Beck"

## Related

[[track-the-distribution-of-agent-turn-lengths-and-the-share-of-its-questions-you-were-glad-it]]
