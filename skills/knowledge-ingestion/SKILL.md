---
name: knowledge-ingestion
description: Integrate verified findings into canonical OpenShelf knowledge and dated briefings.
---

# knowledge-ingestion

Use AGENTS.md as normative policy. Resolve own canonical entity; search existing concepts, techniques, evaluations, signals, experiments, domains and question-led hubs. Preserve uid and created dates. Prefer substantive integration into existing passages; new concepts need distinct reusable questions and adequate evidence. Cross-project empirical generalizations require independent evidence and bounds. Record per-finding mechanism, concept, synthesis pages reviewed and disposition in PR metadata. Link full page IDs inline beside explained claims, preserve directional meaning, distinguish comparisons from established relations. Archive full historical narrative, not a condensed index. Update category and reading-path navigation. Preserve original claims unless explicit correction. No process prose, changelog, quotas or duplicated paragraphs. Verify substantive diff and source support.

## Video ingestion

Use this checklist whenever a finding relies on a recording, whether it came from a daily briefing or a one-off request.

1. **Verify the source and the moments.** Deduplicate by the canonical video ID or media URL, not a share URL or timestamp variant. Use the publisher's recording, chapter list, or a reliable timed transcript to verify what was said and where. If timing cannot be verified, link the full recording and do not guess. Treat anecdotes, demos, and measured results as distinct evidence.
2. **Give the primary recording its own player card.** Follow the [video card format](../../docs/FIGURES.md#video-cards) directly below the canonical page title: a repository-hosted, descriptive thumbnail linked to the canonical watch URL, plus a separate text link that watches from the beginning. Use no time or tracking parameter on either. On AI Frontier, the YouTube thumbnail becomes a click-to-play inline player. For providers that the site cannot embed, retain a labeled direct watch link; do not add raw iframes or claim playback is inline.
3. **Put specific timestamps beside what they support.** Each passage that depends on a specific moment gets a visible label such as `(36:03)` and a link with the matching offset. For YouTube, use `https://youtu.be/VIDEO_ID?t=2163` for 36:03. Give different moments different URLs; do not copy a timestamp between unrelated claims. General references to the whole recording use the beginning link instead.
4. **Check what ships.** Build and check rendered links. On the rendered page, verify that the local thumbnail loads, the inline player is offered for supported video, the separate watch link starts at the beginning, and each labeled timestamp opens the intended moment. Repeat on Pages after deployment. Record any unverified playback or timestamp behavior in the PR, not in the article.

Example: [Ethan Mollick interview](../../wiki/presentations/ethan-mollick-managing-ai-agents.md).
