---
id: run-an-improve-system-skill-that-reads-sessions-since-its-last-run
created: 2026-12-05
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/austin-marchese/7-claude-skills-but-they-get-increasingly-more-powerful_qUApfGl0Xgk_20261130.txt
---

# Run an Improve-System Skill That Reads Your Sessions Since Its Last Run for Corrections, Broken Connections and Contradictions

## TL;DR

Run a maintenance skill periodically that reads the Claude sessions since it last ran and suggests fixes: things you corrected by hand (add context or a skill), contradictions in new context, and broken data connections.

## Why it matters

Austin Marchese treats everything you build as adding maintenance debt: the more you build, the more you owe. His improve-system skill does no new work; it fixes the other six skills. He gives a broken sync connection as an example it would flag so he can fix it.

## How to apply

Create a skill that reads the session history since its last run, then lists: outputs you corrected manually and whether each calls for new context or a new skill; new contextual information that contradicts the knowledge base; connections or synced data sources that stopped working. Have it suggest fixes for you to approve, and run it periodically (Austin does not give a cadence for this one; his data-sync skill runs daily). In Claude Code the session history is the per-session JSONL transcripts under `~/.claude/projects/<project>/`; recording the last run time so the next run knows where to start is this lesson's inference.

Checked: No flag or setting claimed. The transcript location `projects/<project>/<session>.jsonl` under `~/.claude` is confirmed in code.claude.com/docs/en/claude-directory.md (fetched 2026-12-05, Claude Code 2.1.337). The transcript says 'claw session' where Claude session is meant.

## Related

[[create-a-skill-only-for-a-correction-you-keep-having-to-make]], [[sort-your-correction-list-into-project-context-ready-made-skills-and-the-job-skill]]
