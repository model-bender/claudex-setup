---
id: keep-a-fresh-checkout-buildable-without-an-agent
created: 2026-12-27
status: active
supersedes: null
category: workflows
tool: claude-code
source_type: post
sources:
  - https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/
---

# Keep a fresh checkout buildable without an agent

## TL;DR

Keep the setup, build and test steps in the repo so a contributor does not need an agent to reconstruct them.

## Why it matters

An agent can improvise around a missing script and still get a green result. The next contributor may have neither the script nor that conversation.

## How to apply

Try the checked-in instructions in a fresh checkout without an agent. Put any missing step in the project's normal scripts or build system. This is a practical check inferred from the failure Ronacher describes.

> "In some cases the developers that created those projects don’t even know how to contribute to their own code bases without the help of agents, as script runners, makefiles and build setups are no longer maintained or might not even exist.", Armin Ronacher
