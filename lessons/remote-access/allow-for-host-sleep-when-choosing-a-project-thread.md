---
id: allow-for-host-sleep-when-choosing-a-project-thread
created: 2026-12-27
status: active
supersedes: null
category: remote-access
tool: claude-code
sources:
  - transcripts/nate-herk-ai-automation/i-m-begging-you-to-start-using-claude-s-new-projects_9WxDKVf3DWY_20261220.txt
---

# Allow for host sleep when choosing a Project thread

## TL;DR

A cloud coordinator does not keep local work running on a sleeping computer. Choose a cloud thread for portable work that must continue while the host is unavailable.

## Why it matters

Herk wanted to start work from a phone without depending on the desktop. A single Project can contain both local and cloud threads.

## How to apply

Reserve local threads for work that needs the host. The live Claude Code Projects guide checked on 2026-12-27 says a local thread pauses during sleep and stops if the Remote Control process quits.

## Related

[[ask-for-a-thread-to-run-on-your-machine-when-it-needs-local-files]]
