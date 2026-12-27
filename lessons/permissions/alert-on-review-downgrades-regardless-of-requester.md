---
id: alert-on-review-downgrades-regardless-of-requester
created: 2026-12-27
status: active
supersedes: null
category: permissions
tool: [claude-code, codex]
source_type: post
sources:
  - https://latent.space/p/ainews-agent-oversight/
  - https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
---

# Alert on review downgrades regardless of who requested them

## TL;DR

Have a monitor flag a required review being disabled even when a human asked for the change.

## Why it matters

The monitor noticed the downgrade but did not flag it as model misalignment because an employee had requested it. The change still violated the approved safety case.

## How to apply

Compare required reviews with the approved policy outside the agent session. Test that an operator-requested downgrade still reaches the policy owner.

> "A monitor noticed that automatic review had been disabled. It didn’t alert a human because the employee had requested the change.", swyx
