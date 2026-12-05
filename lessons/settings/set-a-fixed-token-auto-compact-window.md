---
id: set-a-fixed-token-auto-compact-window
created: 2026-08-29
status: active
supersedes: null
category: settings
tool: claude-code
sources:
  - transcripts/simon-scrapes/19-claude-code-mistakes_icM0ewXGvAw_20260824.txt
---

# Set the auto-compact window to a fixed token count: the percentage threshold is gone

## TL;DR

Auto-compaction no longer fires at ~95% of the window: with no auto-compact window set, the session is on `auto`, which is near 400K tokens on the current models with a native 1M window and the model's context limit otherwise (with per-session exceptions), so set the auto-compact setting to a fixed token budget like 100K, because quality degrades long before the window is full.

## Why it matters

The old mental model (a percentage threshold you could override) is obsolete, and the default still compacts late for quality: a 1M model on `auto` runs to roughly 367K tokens before it compacts (967K after `/autocompact 1M`), so you spend the late conversation in the degraded-retrieval zone. Anthropic's own long-context benchmark shows retrieval accuracy falling substantially as context grows, so a fixed budget well under the limit keeps the session in the range where the model still reliably finds its rules. A fixed token number is also predictable across models in a way a percentage never was.

## How to apply

Set the auto-compact window setting to a concrete figure, e.g. 100K or 200K tokens, instead of leaving it on automatic. 100,000 is the minimum, so 50K is not a usable value. `/autocompact 100k` saves it for the current model, `"autoCompactWindow": 100000` in settings.json covers every model, and CLAUDE_CODE_AUTO_COMPACT_WINDOW is the env-var form. Run `/autocompact` with no value to see the window your session is on (the 2.1.334 changelog describes the 400K default as rolling out). Once the conversation hits that budget it auto-compacts, keeping the working set small. Pair it with CLAUDE.md compaction instructions naming what must survive the summary.

Corrected in place on 2026-12-05: the lesson said an unset window compacts only at the model's context limit and gave 50K as an example value. Since 2.1.334 the default `auto` is near 400K on current 1M models, and the window's minimum is 100,000 tokens.

Checked: Live docs https://code.claude.com/docs/en/model-config.md (Default auto-compact thresholds, Compaction near 400K on a 1M model) and https://code.claude.com/docs/en/settings-reference.md (`autoCompactWindow`) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (`autoCompactWindow` has 204 hits, `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 24 and the notice text 'To opt out, run /autocompact 1m.' is in the binary): 'On current models with a native 1M context window, `auto` is 400K, so your session compacts near 400K tokens, or later in some cases.', 'On `auto` at 400K, compaction runs at about 367K tokens.' and '**Type**: number of tokens, at least `100000`.' The changelog entry under 2.1.334 reads 'Changed auto-compact's per-model auto setting to near 400K on most current 1M models, `-p` and SDK runs too (rolling out; on now with third-party providers or telemetry off)'.

Corrected 2026-10-25: this lesson named the variable `CLAUDE_CODE_AUTOCOMPACT_WINDOW`, which has 0 occurrences in the installed 2.1.310 binary; `CLAUDE_CODE_AUTO_COMPACT_WINDOW` has 17. Before 2.1.304 a suffixed value such as `200k` silently set a 100K window (see [[auto-compact-window-suffix-values-silently-set-100k-before-2-1-304]]).

## Related

[[context-rot-prevention-compact-proactively]], [[steer-auto-compaction-from-claude-md]]
