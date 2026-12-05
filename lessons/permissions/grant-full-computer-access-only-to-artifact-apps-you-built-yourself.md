---
id: grant-full-computer-access-only-to-artifact-apps-you-built-yourself
created: 2026-12-05
status: active
supersedes: null
category: permissions
tool: claude-code
sources:
  - transcripts/tristen-o-brien/claude-just-dropped-custom-apps-master-it-in-7-minutes_A1ZZhWidkt0_20261129.txt
  - transcripts/nate-herk-ai-automation/claude-artifacts-just-got-a-huge-upgrade_O_-QoxNBDX0_20261126.txt
---

# Grant an installed app full computer access only if you built it or trust everyone who wrote it

## TL;DR

By default an app installed from an artifact can only work with what you hand it. Full access lets it run any program and read, change or delete files without asking each time, and Anthropic does not review these apps, so grant it only to apps you trust, such as the ones you built yourself.

## Why it matters

With full access an app can delete a file without asking first. Since no one reviews the app before you install it, your own judgment of who wrote it is the main safeguard.

## How to apply

Leave apps at the default. Answer each permission request on its merits, and allow full access only for an app you built or whose every author you trust (both speakers say apps you built or trust; the support article says to allow it only if you trust everyone who wrote the app). From the article, not the transcripts: an Allow covers one version of the app, so Claude asks again after any update, including your own edits; a Don't allow stays until you change it; and you can take a permission back from the app's Permissions menu or from File > Apps in Claude Desktop.

Checked: Live support article support.claude.com/en/articles/18516354-install-an-artifact-as-an-app (fetched 2026-12-05). It confirms the warning ('An app with full access can run any program and read, change, or delete your files. Only allow it if you trust everyone who wrote the app. Anthropic doesn't review apps before you install them.') and that an app has to ask before it uses any permission. The article lists five separate permissions (notifications, keyboard shortcuts, float over other windows, menu bar or tray item, full access) rather than one speaker's 'three levels', which is that speaker's own grouping. Also in the article, not the transcripts: Claude generally does not let an app request full access if someone outside your organization wrote part of it or its author cannot be confirmed (on Free, Pro, Max and Ultra plans that means anyone other than you), and on Team plans full access is off until an admin enables it. This is a Claude desktop app feature; nothing here is a Claude Code CLI setting.

