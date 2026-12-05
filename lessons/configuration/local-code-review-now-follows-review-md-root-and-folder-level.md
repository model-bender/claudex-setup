---
id: local-code-review-now-follows-review-md-root-and-folder-level
created: 2026-12-05
status: active
supersedes: null
category: configuration
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Put Review-Only Rules in REVIEW.md: Local /code-review Now Follows the Root File and Folder-Level Ones

## TL;DR

Since Claude Code 2.1.333 a local `/code-review` follows the root `REVIEW.md` on the repository's default branch, and since 2.1.334 also the `REVIEW.md` files in folders above a committed change, so review-only rules no longer have to live in CLAUDE.md to reach local reviews.

## Why it matters

An earlier lesson held that only the managed Code Review service read REVIEW.md, which pushed every shared review rule into CLAUDE.md, where it loads on every turn. The file is read from the default branch, not from the change under review, so a branch cannot loosen its own review.

## How to apply

Commit `REVIEW.md` at the repository root and merge it to the default branch. Add a folder-level `REVIEW.md` for checks that apply only under that folder: 2.1.334 says local reviews also follow REVIEW.md files in folders above a committed change, and the binary's prompt says a folder's file only adds checks and raises how much a problem matters. Start the session in that repository. Update to 2.1.337 or later, which fixed `/code-review` skipping some REVIEW.md rules (past 150,000 bytes, in folders with brackets or parentheses in their name, and sometimes in every folder of a large repository).

Checked: The 2.1.337 binary carries the local review prompt strings ("/code-review's prompt has it follow a folder's REVIEW.md", "Start a session there to follow a REVIEW.md on its default branch", "A folder's REVIEW.md only adds checks and raises how much a problem matters"), found with `command grep -a -o`. The 2.1.333, 2.1.334 and 2.1.337 changelog lines were read from the raw file. The docs page code-review-local.md still said the local command does not read REVIEW.md when fetched on 2026-12-05, so the docs lag the binary here.

> "Added REVIEW.md support to `/code-review`: local reviews now follow the root REVIEW.md on your repository's default branch", Claude Code CHANGELOG 2.1.333

## Related

[[review-md-cap-nits-and-list-paths-to-skip]], [[fix-a-recurring-review-finding-at-its-source-not-per-pr]]
