---
id: ask-claude-for-a-denial-of-wallet-review-with-a-concrete-traffic-scenario
created: 2026-12-05
status: active
supersedes: null
category: prompting
tool: claude-code
sources:
  - transcripts/austin-marchese/your-claude-setup-has-a-security-problem-and-how-to-fix-it_KPaI1IpyZOk_20261202.txt
---

# Ask Claude for a Denial-of-Wallet Review Using a Concrete Traffic Scenario and a Cheapest-Fix Constraint

## TL;DR

If your app calls a paid AI or other metered service, ask Claude what happens if someone hits it a thousand times a minute tonight, whether each path has a rate limit, which calls cost money, and what the cheapest fix is.

## Why it matters

Austin Marchese describes denial of wallet: an attacker keeps asking your chatbot questions, each call costs you money, and you either lose money or hit your AI spend limit and the service goes down. A concrete scenario gets real answers instead of generic advice, naming what costs money covers every metered dependency, and 'cheapest fix' keeps the answer something you can apply today without rebuilding.

## How to apply

Prompt Claude with: if someone hits this app a thousand times a minute tonight, what happens; does each endpoint have a limit on how often it can be called; list everything that costs money per call; give the cheapest fix for each. Ship the rate limits it proposes.

Checked: No mechanism claim. Only fragments of the prompt are read out in the video (a thousand times a minute tonight, whether it has a limit, what it uses that costs money, the cheapest fix); the full prompt in how is this lesson's assembly of them.

