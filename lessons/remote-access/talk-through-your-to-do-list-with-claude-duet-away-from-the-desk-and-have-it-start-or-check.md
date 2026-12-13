---
id: talk-through-your-to-do-list-with-claude-duet-away-from-the-desk-and-have-it-start-or-check
created: 2026-12-13
status: active
supersedes: null
category: remote-access
tool: claude-code
source_type: post
sources:
  - https://x.com/bcherny/status/2131105499487887415
---

# Talk through your to-do list with Claude Duet away from the desk and have it start or check Claude Code sessions from the same thread

## TL;DR

Claude Duet (out of research preview on 2026-12-10) lets you start a Claude Code session, or check on one running on your computer, from the same chat thread. A to-do list talked through on a walk can come back as a working PR or landed code.

## Why it matters

It is a way into Claude Code from outside the terminal, separate from Remote Control, Dispatch and /teleport. Boris Cherny describes using it on walks to work through his to-do list. No lesson in the library mentions Duet.

## How to apply

In Duet, ask it to start a Claude Code session on a repo, or check on one already running. Per the Claude Help Center article, Duet is designed to ask before it messages a session unless you choose to always allow it. For a session on your computer, it may first ask you to limit the chat to your trusted devices. The same article says Duet is not available on plans billed in the UK, Switzerland or the EEA.

Checked: Mechanism confirmed on the live help article https://support.claude.com/en/articles/17631495-get-started-with-claude-duet ("Updated this week"), section "Work with projects, Claude Code, and Cowork": "Claude Duet can work with your projects, Claude Code sessions, and Cowork tasks. For example, you can ask it to start a Claude Code session or to post an update in a project. It's designed to ask before it messages a session, task, or project, unless you choose to always allow it. For a session on your computer, it may first ask you to limit the chat to your trusted devices." No Duet command, flag or setting exists inside Claude Code: `command grep -c -a -- 'Duet'` on the 2.1.346 binary returns 2, both unrelated substrings of minified identifiers. The post date (Dec 10) is shown on the r.jina.ai render of x.com/bcherny and matches the @claudeai launch post it quotes (x.com/claudeai/status/2131090969177334183).

> "I talk through my to-do list with Duet on walks, and by the time I’m back Claude either has a working PR or the code is already landed and ready for me to use. From the same thread, I can start a Project or a Claude Code session, or check on one that’s running on my computer.", Boris Cherny

## Related

[[dispatch-routes-tasks-by-type-desktop-must-stay-open]]
