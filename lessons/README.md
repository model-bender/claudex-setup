# Lessons

Actionable lessons for Claude Code, Claude Design and Codex. `/extract-lessons` mines transcripts and `/extract-social-lessons` mines public posts and documentation.

## File layout

- `INDEX.md`, auto-maintained list of active lessons. Read this first.
- `<category>/<slug>.md`, one file per actionable claim. The folder names the topic; `tool` names the product or products the reader uses.
- `.processed.json` tracks processed transcripts. `.processed-social.json` tracks processed posts.

## Lesson file format

```markdown
---
id: parallel-tool-calls
created: 2026-04-25
status: active            # active | superseded
supersedes: null          # id of file this replaces, or null
category: workflows
tool: claude-code         # or a list, e.g. [claude-code, codex]
sources:
  - transcripts/path/to/transcript.txt
---

# Lesson title

## TL;DR

One-sentence takeaway.

## Why it matters
...

## How to apply
...
```

## Supersession rule

Newer lessons win. If `/extract-lessons` finds a lesson that contradicts an existing active lesson on the same topic, it writes a **new** file (so each run produces new lessons, not edits) and marks the old one `status: superseded` with a `superseded_by: <new-id>` field. The new file gets `supersedes: <old-id>`. `INDEX.md` only lists `status: active`.

## Consolidation

`/extract-lessons` only ever adds. Run `/consolidate-lessons` periodically to merge near-duplicate active lessons into one canonical file and prune dead `superseded` files, so the archive and `INDEX.md` stay signal-dense rather than growing unbounded. Use `/consolidate-lessons dry-run` to preview the plan first.

## Promoting proven lessons

Promotion is manual. Put a proven rule that both tools should follow in `AGENTS.md`. Put Claude Code-only guidance in `CLAUDE.md`, which imports `AGENTS.md`. Do not duplicate a rule in both files.
