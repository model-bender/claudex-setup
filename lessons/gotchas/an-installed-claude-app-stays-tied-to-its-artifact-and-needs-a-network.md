---
id: an-installed-claude-app-stays-tied-to-its-artifact-and-needs-a-network
created: 2026-12-05
status: active
supersedes: null
category: gotchas
tool: claude-code
sources:
  - transcripts/mark-kashef/claude-apps-lock-you-in-here-s-the-way-out_ekzc-mCrtdQ_20261129.txt
---

# Know that an installed Claude app still depends on its artifact and on being online

## TL;DR

Installing an artifact as a desktop app does not make it standalone. It is still the same artifact, and it only opens while you are online and signed in to Claude Desktop. In the creator's demo it stopped working with Wi-Fi turned off.

## Why it matters

If the artifact is deleted, taken down or no longer shared with you, the app goes with it: the support article says Claude then usually offers to uninstall the app when you open it. Requests the app makes to Claude also count toward your plan's usage limits. So something you need every day should have its files and code somewhere you control (the creator's advice).

## How to apply

Before relying on a Claude app daily, decide whether losing the artifact or the connection is acceptable. If not, rebuild it as your own app.

Checked: Confirmed in the support article https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app (fetched 2026-12-05; feature in beta, Claude for Mac or Windows 6.28899.0 or later, Linux 18.19841.1): 'It's still the same artifact', 'To open an app, you need to be online and signed in to Claude Desktop', 'If the artifact is deleted, taken down, or no longer shared with you, Claude usually offers to uninstall the app when you open it', and 'any requests an app makes to Claude, count toward your plan's usage limits'. The Wi-Fi test itself is the creator's demo.

## Related

[[shared-artifact-links-need-a-claude-account-to-open]]
