---
id: replace-codex-cloud-and-codex-apply-in-scripts-with-codex-exec-cloud-which-exits-with-an
created: 2026-12-13
status: active
supersedes: null
category: automation
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.175.0
---

# Replace codex cloud and codex apply in scripts with codex exec --cloud, which exits with an error when the Cloud thread needs approval

## TL;DR

The `codex cloud` and `codex apply` subcommands are gone; scripted Cloud runs now go through `codex exec --cloud`, which fails loudly instead of waiting when the thread needs a human.

## Why it matters

Any script or CI job calling `codex cloud ...` or `codex apply` breaks outright on 0.175.0. The replacement has a useful property for unattended use: per PR #65586 it exits with an error "if the Cloud thread needs approval or user input", so a stuck run surfaces as a non-zero exit.

## How to apply

Rewrite Cloud jobs as `codex exec --cloud [--env <ENV_ID>] --json "<prompt>"` and treat a non-zero exit as "needs a human"; note the shipped flag is `--env`, not the `--cloud-env` named in the PR description.

Checked: `codex --help` on Windows 0.177.1 lists no `cloud` or `apply` subcommand; `codex exec --help` on 0.177.1 lists `--cloud` ("Open the session on Codex Cloud"), `--env <ENV_ID>` and `--json`; exit-on-approval behaviour read from PR #65586 body (merged 2026-12-03), not exercised (it would start a Cloud task).

> "Removed the legacy `codex cloud` and `codex apply` commands. Use `codex exec --cloud` for non-interactive Cloud runs.", Codex CLI release notes 0.175.0 (PRs openai/codex#65173, #65586)

## Related

[[pick-the-codex-integration-layer-by-job-exec-sdk-app-server]]
