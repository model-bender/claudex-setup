---
id: reload-plugins-after-a-repo-local-plugin-install
created: 2026-09-01
status: active
supersedes: null
category: plugins
tool: claude-code
sources:
  - transcripts/simon-scrapes/every-claude-code-memory-system-compared-so-you-don-t-have-to_20260424.txt
---

# Run /reload-plugins After Installing a Repo-Local Plugin if the Install Summary Leaves It Pending

## TL;DR

Installing a plugin scoped to just the current repo writes to `.claude/settings.local.json` and does not always activate it in the open session: read the last sentence of the install summary, and if it says `Run /reload-plugins to apply.` and the plugin is still pending, run `/reload-plugins` (or restart) before Claude Code will use it.

## Why it matters

A plugin that's present in settings but not reloaded looks installed yet its skills and hooks never fire, which reads as a broken plugin rather than a missing activation step.

Corrected in place on 2026-12-05: the lesson spelled the command `/reload plugins` and said an install never activates the plugin. The command is `/reload-plugins`, with a hyphen. An install can activate the plugin by itself, and the install summary says whether it did.

## How to apply

After running `/plugin marketplace add <repo>` and `/plugin install <name>` scoped to 'this repo only', read the last sentence of the install summary. `Plugin is now active.` means there is nothing more to do. `Run /reload-plugins to apply.` means a reload is needed: when you installed from the `/plugin` panel, the panel closes and Claude Code runs the reload for you. If that reload would invalidate the prompt cache, it warns and leaves the plugin pending. Then run `/reload-plugins --force` to activate it without a full restart, at the cost of one uncached request, or leave it for the next session start.

Checked: Live docs https://code.claude.com/docs/en/commands.md (`/plugin` and `/reload-plugins` rows) and https://code.claude.com/docs/en/plugins/install.md (Read the install summary, Choose an install scope) fetched 2026-12-05 with curl, Claude Code 2.1.337 installed (the binary holds `/reload-plugins` 77 times and `/reload plugins` 0 times, and holds both `Plugin is now active.` and `Run /reload-plugins to apply.`): 'Claude Code can activate a plugin during the install; the install summary tells you whether it did or whether to run `/reload-plugins`', '**Reload needed**: `Run /reload-plugins to apply.` The panel closes and Claude Code runs that reload for you. If the reload would invalidate the prompt cache, it warns and leaves the plugin pending instead. Run `/reload-plugins --force` to activate it anyway, which costs one uncached request.' and '**Local scope**: the plugin is enabled for you in this repository only. The entry goes in `.claude/settings.local.json`.'

## Related

[[plugin-system-install-from-marketplace]]
