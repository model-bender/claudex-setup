---
id: when-a-codex-cloud-chat-fails-to-reconnect-press-ctrl-r-instead-of-quitting-the-draft-and
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: codex
source_type: canonical
sources:
  - https://github.com/openai/codex/releases/tag/rust-v0.174.0
---

# When a Codex Cloud Chat Fails to Reconnect, Press Ctrl+R Instead of Quitting: the Draft and Queued Messages Are Kept

## TL;DR

Since 0.174.0 a dropped Cloud connection recovers missed replies and holds queued messages until history catches up; if the automatic retry gives up, Ctrl+R retries by hand.

## Why it matters

Quitting and resuming after a disconnect throws away the unsent draft and can send queued messages against a stale transcript.

## How to apply

Leave the terminal open after a disconnect, wait for the automatic reconnect, and press Ctrl+R if it reports failure.

Checked: The 0.174.0 native binary contains "Automatic reconnect failed. Check the server and press Ctrl+R to retry. Your draft is still editable." Not exercised against a live Cloud chat.

> "After a Cloud disconnect, the terminal can recover missed replies even in long chats, preserve your draft, and wait to send queued messages until history catches up. Press `Ctrl+R` if automatic reconnection fails.", Codex CLI release notes 0.174.0

