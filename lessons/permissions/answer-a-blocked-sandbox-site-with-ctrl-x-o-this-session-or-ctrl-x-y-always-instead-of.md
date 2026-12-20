---
id: answer-a-blocked-sandbox-site-with-ctrl-x-o-this-session-or-ctrl-x-y-always-instead-of
created: 2026-12-20
status: active
supersedes: null
category: permissions
tool: claude-code
source_type: canonical
sources:
  - https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
---

# Answer a blocked sandbox site with ctrl+x o (this session) or ctrl+x y (always) instead of editing settings

## TL;DR

Sandboxed network calls to unlisted hosts now fail fast and you grant access afterwards with two chords.

## Why it matters

A command to a site you have not allowed now fails at once and a card asks after the turn, so treat that first failure as expected rather than a bug.

## How to apply

Let the turn finish, then press ctrl+x o for this session or ctrl+x y to always allow; 2.1.353 adds ctrl+x d to deny, and deleting a site's rule in /permissions ends its always-allow with no restart, in foreground sessions.

Checked: Ctrl+X chord is a UI binding, not greppable; changelog 2.1.349 and 2.1.353 only.

> "Changed the sandbox's network prompt: a command to a site you haven't allowed now fails at once; a card asks after the turn. `Ctrl+X O` allows it this session, `Ctrl+X Y` always, and Claude retries", Claude Code CHANGELOG 2.1.349

## Related

[[sandbox-plus-http-proxy-domain-allowlist-for-skip-permissions]]
