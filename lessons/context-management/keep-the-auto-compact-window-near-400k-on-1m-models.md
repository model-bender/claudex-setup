---
id: keep-the-auto-compact-window-near-400k-on-1m-models
created: 2026-12-05
status: active
supersedes: null
category: context-management
tool: claude-code
source_type: post
sources:
  - transcripts/nate-herk-ai-automation/unfortunately-never-hitting-your-claude-limit-is-too-easy_H2nWsau3ItE_20261202.txt
  - https://www.reddit.com/r/ClaudeAI/comments/1x5vtb1/forcing_context_window_to_250k_has_dramatically/
  - https://www.reddit.com/r/ClaudeAI/comments/1x5vtb1/forcing_context_window_to_250k_has_dramatically/pgr132e/
  - https://www.reddit.com/r/ClaudeAI/comments/1x61pdw/3_months_on_max_20x_585_paid_17305_at_api_prices/
  - https://www.reddit.com/r/ClaudeCode/comments/1x7ifnd/i_went_from_exhausting_claude_codes_weekly_limits/
  - https://www.reddit.com/r/ClaudeCode/comments/1x6qgsc/small_habits_that_cut_my_token_usage_a_lot/pgxpmgv/
---

# Keep the auto-compact window near 400K on 1M-context models (check you have not opted out)

## TL;DR

On a 1M model every message re-sends the whole conversation, so compacting near 400K instead of near 1M keeps each request smaller and stretches a subscription's weekly usage. Current Claude Code already defaults to that (`auto`): run `/autocompact` with no value to check, `/autocompact auto` if you opted out, and go lower (for example `/autocompact 250k`) if the week still runs out.

## Why it matters

The cost shape is measured, not guessed: one user's three months of transcripts priced at API rates were dominated by cache reads ("33.4B tokens read from cache"), and 20 sessions out of 691 accounted for $16,047 of the $17,305 total. A session that runs for days pays for its entire history on every step, which dwarfs savings from lowering effort. One Max 20x user reports that forcing the window from 1M down to 250K turned a weekly limit that ran out in about 2 days into one that lasts the week. This is the cost argument for a smaller window; the quality argument is in the lesson on setting a fixed token window.

The transcript says Claude Code does not auto-compact until about 967,000 tokens on 1M models, and cites one developer whose logs showed that typing `/autocompact 400k` would have saved 29% of their weekly usage (the speaker's report, not verified here). From the docs check, that default is out of date: a session now uses `auto`, which is 400K on current native 1M models, so compaction runs at about 367K. About 967K applies after `/autocompact 1M`, with a saved 1M window, or on Claude Code before v2.1.334. So the advice is right, and on a current version the work is mostly to confirm you have not opted out.

## How to apply

Run `/autocompact` with no value to see the session's window. If it is 1M, run `/autocompact auto` or `/autocompact 400k`; the command saves the window for the current model under `modelSettings` in your user settings, so set it once on each model you use. Also look for a top-level `autoCompactWindow` in `~/.claude/settings.json` and for `CLAUDE_CODE_AUTO_COMPACT_WINDOW` in your environment, which takes precedence over the command, the flag and the setting. `claude --autocompact <auto|tokens>` sets the window for one launch.

To go below the default, run `/autocompact 250k`. One reply in the Reddit thread suggests exactly this; the poster does not say how they set it, and another user cut to 400K as one of four changes, so neither isolates the window's effect. Prefer handing off to a fresh session over letting one session run for days.

From the docs, not the sources: on `auto` a session can still run past 400K when it starts by resuming a conversation already past 400K, runs as a Desktop or cloud scheduled task, or sends more than about 180K tokens of system prompt, tools and instruction files with each request.

Checked: Claude Code 2.1.337: `/autocompact`, `autoCompactWindow`, `modelSettings` and `CLAUDE_CODE_AUTO_COMPACT_WINDOW` are in the binary, and `claude --help` lists `--autocompact <auto|tokens>`. Live docs code.claude.com/docs/en/model-config.md (fetched 2026-12-05): 'On current models with a native 1M context window, `auto` is 400K', 'On `auto` at 400K, compaction runs at about 367K tokens', after `/autocompact 1M` 'compaction runs at about 967K tokens', and versions before v2.1.334 use 1M. The transcript's 967K default is therefore stale on a current version; the 29% figure was not verified. The changelog says "Changed `/autocompact` to save the auto-compact window per model" (2.1.288). The usage effects are user-reported, not measured here. Merged 2026-12-05 with the 2026-10-19 lesson on shrinking the window to 250K, which made the same claim from the Reddit sources before `auto` became the default.

> "Now that I have forced the context window to 250k down from 1M my usage lasts the whole week again.", u/Standard-Reply-04 on r/ClaudeAI

> "Almost all of the cost is cache reads: 33.4B tokens read from cache over the period. Every turn re-sends the whole conversation, so a session that runs for days pays for its entire history on every turn.", u/dspv on r/ClaudeAI

## Related

[[set-a-fixed-token-auto-compact-window]], [[set-autocompact-once-for-each-model-you-use]], [[dedupe-on-message-id-when-summing-tokens-from-claude-code-transcripts]]
