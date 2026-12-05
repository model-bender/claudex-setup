---
id: turn-each-repeat-correction-into-a-failing-check-not-another-rule-line
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/spacex-engineer-explains-the-new-rules-of-building-with-ai_M7DZS0WnrGA_20261205.txt
---

# When you correct Claude on a repeat mistake, ask it to write a check that fails if it recurs, not another rules line

## TL;DR

A line in CLAUDE.md can be read and skipped. A test that runs on its own and says pass or fail cannot. After a repeat correction, ask for the check.

## Why it matters

Lauren Tan's point, relayed by Nate Herk, is that a deterministic check is more reproducible and more trustworthy than prose, and that enough of them leave little for code review. Nate planted a total-not-updating bug on a checkout page. Claude caught and fixed it within that chat, but that check lived only in the chat. He gave the one-line request to a fresh session, which wrote a test that uses the page like a customer and compares the total to the actual math. When he broke the page on purpose, the test went red on three checks and showed the wrong dollar amounts; with the fix back in, it went green.

## How to apply

Next time you correct a mistake Claude has made before, say: turn this into an actual check that fails automatically if this ever happens again. Nate ran it in a fresh session. Confirm the test goes red when you reintroduce the bug and green when fixed, then keep it in the suite.

Checked: 2026-12-05, no mechanism claim. Dedupe found the lint-rule lesson (static CI rules with the fix in the message), which overlaps in spirit; this lesson is the per-correction behaviour test habit, aimed at bugs a lint rule cannot see.

## Related

[[encode-agent-mistakes-as-lint-rules-with-the-fix-in-the-message]], [[keep-claudes-throwaway-test-scripts-in-the-test-suite]], [[when-a-correction-becomes-a-rule-have-an-agent-backfill-existing-code]]
