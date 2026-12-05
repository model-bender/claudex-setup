---
id: set-option-as-meta-so-alt-t-toggles-thinking
created: 2026-08-31
status: active
supersedes: null
category: commands
tool: claude-code
sources:
  - transcripts/ray-amjad/anthropic-just-connected-claude-code-to-your-browser_20260307.txt
  - transcripts/john-kim/his-claude-code-workflow-is-insane_20260307.txt
  - transcripts/john-kim/new-claude-code-updates-are-so-cool_20260424.txt
  - transcripts/john-kim/how-i-use-claude-code-meta-staff-engineer-tips_20260307.txt
  - transcripts/andrew-codesmith/900-hours-of-learning-claude-code-cursor-in-10-minutes_20260307.txt
  - transcripts/ray-amjad/my-claude-code-workflow-for-2026_20260307.txt
  - transcripts/simon-scrapes/the-only-claude-code-updates-you-need-to-know-apr-2026_20260424.txt
---

# Option+T or Alt+T Toggles Thinking Mid-Session, Only on Models That Let You Turn It Off

## TL;DR

Option+T on macOS, or Alt+T on Windows and Linux, toggles Claude Code's thinking mode mid-session, no restart or re-prompt needed, and on macOS it works without setting Option as Meta. On Opus 5.5, Sonnet 5.5, Haiku 5.5 and the Fable models the toggle has no effect, because thinking cannot be turned off there. Still set the left Option key to act as Meta in your terminal preferences, because the other Alt shortcuts need it.

## Why it matters

Flipping thinking mode per step is useful on a model that allows it. Extended thinking is a per-prompt decision more than a per-session one: some prompts benefit from deeper reasoning while others just pay its cost, and a working keybinding makes switching cheap enough that you actually do it at the moment of prompting. On the current models there is no switch to flip: the model decides per step how much to think based on the effort level, so effort is the per-prompt dial there.

The Option-as-Meta setting still earns its place on macOS. Most terminals do not send Option as a modifier by default, so shortcuts such as Alt+B, Alt+F, Alt+D, Alt+Y and Alt+P silently never work until it is enabled.

Corrected in place on 2026-12-05: the lesson said Alt+T is unreachable on macOS until Option is set as Meta, and did not say the toggle has no effect on the current models. The current docs contradict the first and add the second (the id keeps its old name so existing links still resolve).

## How to apply

On a model where thinking can be turned off, press Option+T (macOS) or Alt+T (Windows and Linux) inside a Claude Code session to switch thinking mode on or off mid-session, flipping it on before prompts that need deeper reasoning and off again for quick iterations. On Opus 5.5, Sonnet 5.5, Haiku 5.5 and the Fable models, the session toggle shows `Thinking can't be turned off`, so adjust the effort level instead. Separately, open your terminal's preferences and enable 'left Option key is Meta' (or your terminal's equivalent) so the other Alt shortcuts work.

Checked: Live docs https://code.claude.com/docs/en/interactive-mode.md and https://code.claude.com/docs/en/model-config.md (Extended thinking) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (`"meta+t":"chat:thinkingToggle"` and `Thinking can't be turned off` both present in the binary): 'Enable or disable extended thinking mode. Has no effect on Opus 5.5, Sonnet 5.5, Haiku 5.5, or the Fable models, which always use extended thinking. Works on macOS without configuring Option as Meta' and 'Option/Alt key shortcuts (`Alt+B`, `Alt+F`, `Alt+D`, `Alt+Y`, `Alt+P`) require configuring Option as Meta in your terminal.'

## Related

[[chrome-extension-for-browser-testing]], [[voice-dictation-for-longer-richer-prompts]]
