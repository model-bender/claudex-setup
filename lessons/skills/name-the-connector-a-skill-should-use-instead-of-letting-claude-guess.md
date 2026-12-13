---
id: name-the-connector-a-skill-should-use-instead-of-letting-claude-guess
created: 2026-12-13
status: active
supersedes: null
category: skills
tool: claude-code
sources:
  - transcripts/austin-marchese/everything-you-know-about-claude-plugins-is-outdated_ErWXbg3ac-Q_20261209.txt
---

# Name the connector in the skill ("for my content calendar, use Notion") so Claude does not pick between similar tools

## TL;DR

With many connectors on, the common failures are wrong tool selection and wrong parameters, especially for similar tool names. A skill line that names the connector for each job removes the guess.

## Why it matters

Austin Marchese says Anthropic measured accuracy of an Opus model rising from 49 percent to 74 percent when only needed tools were loaded, and that more tools means more chances to choose wrongly. His own fix is to point Claude at one obvious place for web or content research.

## How to apply

In the skill, write the routing explicitly, for example for the content calendar use Notion. Review connectors periodically and turn off those you do not use, judging by value per tool rather than total tools.

Checked: No mechanism claim. The 49 to 74 percent figure is relayed and unverified. Note the library holds a lesson that tool search loads schemas on demand, which weakens the case for pruning but not for explicit routing.

## Related

[[stop-pruning-mcp-servers-tool-search-loads-schemas-on-demand]]
