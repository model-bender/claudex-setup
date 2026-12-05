---
id: when-a-shared-package-changes-review-its-unchanged-consumers-too-a-diff-review-will-not
created: 2026-12-05
status: active
supersedes: null
category: workflows
tool: [claude-code, codex]
source_type: post
sources:
  - https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security
---

# When a Shared Package Changes, Review Its Unchanged Consumers Too: a Diff Review Will Not Reach Them

## TL;DR

In a monorepo, a diff-scoped review of a shared library sees only the library; run a second, path-scoped review over the library plus the services that depend on it.

## Why it matters

The risk of a change to shared auth or parsing code lands in callers whose files are not in the diff. The post is explicit that this mapping is yours to maintain: "it is not automatically configured by adding Codex."

## How to apply

Use ownership or build metadata to list a changed package's consumers, then review them together. With the Codex Security CLI that is a separate run with repeated `--path` flags, since `--diff` and `--path` cannot be combined; with any other reviewer, name the consumer directories in the review prompt.

Checked: The live Codex Security CLI reference lists `--path PATH` ("Repeat the flag for more paths") and states "`--path`, `--diff`, and `--working-tree` are mutually exclusive." The CLI was not installed or run.

> "For example, a change to `packages/auth` may require reviewing both services even when their files are unchanged.", OpenAI developer blog
