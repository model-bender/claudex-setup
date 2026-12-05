---
id: do-not-pay-for-fable-5-2-on-accelerator-kernel-or-llm-architecture-work-it-performs-at-about
created: 2026-12-05
status: active
supersedes: null
category: model-selection
tool: claude-code
source_type: post
sources:
  - https://www.dbreunig.com/2026/11/27/proactivity-can-read-as-sabotage.html
---

# Do Not Pay for Fable 5.2 on Accelerator-Kernel or LLM-Architecture Work: It Performs at About Opus 5.5 There by Design

## TL;DR

Anthropic trained Fable 5.2 to not advance on the narrow research skills that speed up AI development, so for accelerator kernel optimisation and LLM architecture work it is no better than Opus 5.5.

## Why it matters

Routing that work to Fable spends the dearer model for Opus-level results, and weaker output there can be mistaken for sabotage. Per the same launch post the limit is a training change, not something applied at inference time, and agentic coding, hardware development and traditional ML research are stated to be unaffected.

## How to apply

Send kernel-optimisation and model-architecture tasks to Opus 5.5 (or another vendor's model; Breunig's own takeaway is "If you’re training ML models, use Astra or Neon!", which I could not verify). Keep Fable 5.2 for everything else, and in these areas have it check documentation rather than trust its recall.

Checked: The quoted sentence is a block quote in Breunig's post; I confirmed the same sentence verbatim on the live launch page https://www.anthropic.com/claude-fable-and-mythos-5-2 (curl, HTTP 200), together with the follow-on sentence that agentic coding, hardware development and traditional ML research were not affected. Breunig's line that benchmarks show Fable 5.2 below GLM-5.3 on AI development (aribench.com) was not checked.

> "Thus, in relevant areas, including accelerator kernel optimization and improving large language model architectures, Fable 5.2 and Claude Mythos 5.2 perform at about the level of Opus 5.5.", Drew Breunig (quoting Anthropic's Fable 5.2 launch post)
