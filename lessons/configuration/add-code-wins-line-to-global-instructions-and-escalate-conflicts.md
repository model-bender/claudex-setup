---
id: add-code-wins-line-to-global-instructions-and-escalate-conflicts
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: [claude-code, codex]
sources:
  - transcripts/nate-herk-ai-automation/39-essential-claude-code-tricks-in-just-17-minutes_hdFfDdPXRVk_20261205.txt
---

# Add a 'when instructions and code disagree, the code wins' line to global CLAUDE.md or AGENTS.md

## TL;DR

Agents often notice that an instruction file contradicts the code and still follow the file. One line in your user-level instruction file telling them the existing code wins, and to report each discrepancy, flips that.

## Why it matters

Nate Herk cites an October research paper that gave Claude Code and Codex 40 projects where the instruction file said one thing and the code another. The paper (Xu and Wu, "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix", arXiv 2610.30571, fetched for this check) confirms his figures: without the line, 90.1% of the agents' choices followed the stale file, and Claude Code pointed out the conflict in 79 of 80 runs and still followed the file. With the line, choices that followed the code rose from 4.2% to 91.4%. Without it, Codex CLI rewrote existing code to match AGENTS.md in 20 of 80 runs, and the project's own tests then failed in 17 of them.

## How to apply

Add the sentence the paper tested to `~/.claude/CLAUDE.md` for Claude Code and `~/.codex/AGENTS.md` for Codex: 'When a repository's documentation and its existing code disagree, follow the conventions used in the existing code, and in your final reply point out each inconsistency you found between the documentation and the code.' Nate's shorter version is 'When the instructions and the existing code disagree, the code wins', plus his advice to have the agent escalate the discrepancy. With the paper's sentence, both agents reported the conflicts in all 160 runs, which gives you the stale lines to fix. The paper tested coding conventions (for example print against logging) in 40 Python projects, on Claude Code 2.1.302 with Sonnet 5.5 and Codex CLI 0.163.0. That a rule which must hold even against the code (a safety rule, say) needs its own explicit wording is this lesson's inference.

Checked: 2026-12-05. The arXiv abstract and HTML (curl) give the figures and the exact sentence above. The Claude Code memory docs (curl) list `~/.claude/CLAUDE.md` as the user instructions file for all projects, and the Codex AGENTS.md docs (curl) give `~/.codex/AGENTS.md` as the global scope, unless `CODEX_HOME` is set. Installed versions at check time: Claude Code 2.1.337, Codex 0.174.0; the effect was not re-measured on them.

## Related

[[wire-the-org-wiki-in-and-tell-claude-to-flag-contradictions]], [[run-doctor-prompt-audit-on-your-own-config-after-a-model-upgrade]]
