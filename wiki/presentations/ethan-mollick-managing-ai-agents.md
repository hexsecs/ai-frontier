---
uid: 60d2c659-c69a-432f-86c8-d87e0648e1c6
title: "Ethan Mollick on managing AI agents without giving up judgment"
summary: Mollick describes delegating search and prototype work while retaining control over research choices, interpretation, and consequential actions.
type: presentation
created: 2026-12-07
updated: 2026-12-07
depth: full
sources:
  - url: https://www.youtube.com/watch?v=sHHYVvG_C4Q
    retrieved: 2026-12-07
  - url: https://marinamogilko.co/episode/sHHYVvG_C4Q/
    retrieved: 2026-12-07
---

# Ethan Mollick on managing AI agents without giving up judgment

[![Play Ethan Mollick’s interview on managing AI agents — Silicon Valley Girl](./ethan-mollick-managing-ai-agents-thumbnail.jpg)](https://www.youtube.com/watch?v=sHHYVvG_C4Q)

**▶ [Watch from the beginning on YouTube](https://www.youtube.com/watch?v=sHHYVvG_C4Q)** · Ethan Mollick with Marina Mogilko · Silicon Valley Girl · 53 min · November 3, 2026

Marina Mogilko interviewed Wharton professor Ethan Mollick for *Silicon Valley Girl* on November 3, 2026. This is a first-person account of how he uses agents, not a controlled evaluation. Read the [host’s transcript](https://marinamogilko.co/episode/sHHYVvG_C4Q/).

## Delegate the work between decisions

In the [research workflow segment (36:03)](https://youtu.be/sHHYVvG_C4Q?t=2163), Mollick describes investigating the shapes of stories. Instead of letting an agent carry out its preferred approach, he asked it to propose ways to tackle the question, gave feedback, then had it prototype several options. He compared the results, proposed combining parts of two approaches, and asked the agent to surface cases where its approach appeared wrong. He delegated locating stories and building analysis tooling while keeping method selection and interpretation in the conversation.

That is not a fixed sequence to encode in every agent. The transferable idea is to choose checkpoints where intermediate artifacts can still change the direction. A person who only edits the final draft cannot recover options that were never explored. Conversely, a checkpoint that cannot change a decision adds delay without serving this purpose.

## Separate judgment, verification, and permission

In the [book fact-checking example (39:55)](https://youtu.be/sHHYVvG_C4Q?t=2395), Mollick reports that an AI fact-checking pass flagged possible errors, including ones in sources cited by his book. Treat those flags as leads: [[techniques/verification-and-evidence]] explains why the checker’s output still needs to be tested against the underlying evidence. The interview does not give an accuracy denominator or reference set.

Mogilko describes a [form sent unexpectedly (41:11)](https://youtu.be/sHHYVvG_C4Q?t=2471), and Mollick recounts an [email sent against his expectation (42:03)](https://youtu.be/sHHYVvG_C4Q?t=2523). The incidents are self-reported, but illustrate a separate design question: [[concepts/delegated-authority-and-revocation|permission to draft is not permission to send]]. Retaining a choice in the conversation is useful for judgment; a scoped permission or approval gate is what constrains a consequential write.

## What the title does and does not support

At [7:26](https://youtu.be/sHHYVvG_C4Q?t=446), Mollick distinguishes selling software from using software to deliver something else in a domain the founder knows. This is an entrepreneurship argument, not a measured forecast that software companies cannot succeed.

## A test worth running

For a small research question, use the same source pack and budget in two arms. In one, let the agent choose its own method and deliver a conclusion. In the other, ask for competing approaches and a sample result from each before the person selects one. Have a reviewer who does not know which arm produced each artifact check unsupported conclusions, overlooked alternatives and quality of evidence. Record the extra review time. The useful result is whether that checkpoint improves this task enough to justify its cost, not whether all work should stay human-led.
