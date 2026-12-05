---
id: red-team-prompt-skeptic-framing-ranked-report-no-edits-then-rerun-after-fix
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/austin-marchese/your-claude-setup-has-a-security-problem-and-how-to-fix-it_KPaI1IpyZOk_20261202.txt
---

# Red-Team Your App With a Skeptic Prompt That Ranks Findings and Changes Nothing, Then Fix and Re-Run to Prove It Closed

## TL;DR

Ask Claude to attack the app assuming the builder made mistakes, check specific areas, rank findings worst first and edit nothing. Then have it fix the worst ones and run the same prompt again.

## Why it matters

Austin Marchese says each line of his prompt does a job. 'Assume that whoever built it made mistakes' makes Claude a skeptic rather than a reviewer who assumes the code is fine. Ranking worst to least bad keeps the scariest items first instead of a list of 40 or 50. 'Don't change anything yet' lets you read the report before anything is touched. Re-running the prompt after the fix proves the hole is closed. He calls the whole attack, fix and re-run cycle purple teaming. The skeptic line's effect is his claim; a library lesson reports that on Fable 5.2 neutral and adversarial review prompts caught the same bugs, so the ranked report, the no-edit rule and the re-run are the parts to keep whatever the model.

## How to apply

Prompt: act like you are red-teaming an app I just built; assume the builder made mistakes; check login and permissions, the security rules on every database table, passwords or keys left in the code, and anything with no limit on how often it can be called; rank findings from worst to least bad; do not change anything yet. Read the report. Then ask Claude to fix the worst items and run the identical prompt again.

Checked: No mechanism claim: a prompt pattern. The prompt wording in How to apply is assembled from the lines Austin reads out, not his full on-screen prompt. Keeping the structure regardless of model is this lesson's inference.

