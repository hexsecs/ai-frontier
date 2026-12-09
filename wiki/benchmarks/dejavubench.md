---
uid: 04ccd4c9-7bfb-40cf-b7a5-fd37ee65e27b
title: "DejaVuBench"
summary: "A six-suite benchmark separates experience reuse across tasks from feedback-driven revision across retries."
type: benchmark
created: 2026-12-09
updated: 2026-12-09
depth: deep
sources:
  - url: https://arxiv.org/html/2612.10884v1
    retrieved: 2026-12-09
---

# DejaVuBench

[Fan et al., December 7, 2026 preprint, §§3–4 and Appendix D](https://arxiv.org/html/2612.10884v1) benchmark two forms of transfer. Task streams carry experience across related but distinct tasks and can change policy partway through. Retry workloads repeatedly grade a task while varying what the agent remembers and what the verifier reveals. The tested memory arms include in-context experience, an editable file store and harness-extracted Mem0 notes; not every arm appears on every task.

## Evidence

In the authors’ APIArch evaluation, file-backed Sonnet 5.5 consumed about 150,000 input tokens per recorded task versus about 408,000 for the memory-free control, but passed 31.8% versus 57.9% (Table 2). For a counterexample, the same table reports DeepSeek V4.1 Flash’s PolicyDesk pass rate rising from 48.1% to 86.0% with the file store in those runs. Seed variance is sometimes large, and the reported Mem0 token totals omit extraction calls. The study measures these configurations, not a fixed effect of all external memory.

On repeated tasks, detailed feedback helped more than binary feedback in the reported SWE-Marathon comparison. A trace review also found that most helpful recorded reads in that workload restored progress rather than explaining failure (§4.2). Replaying a saved work product and learning a transferable rule are different outcomes. Compare [[projects/seq-k]] for sequential feedback versus independent sampling, and [[techniques/gated-admission-and-revalidation]] for conditions that invalidate a stored rule.

**Practical check:** Include both a stable-policy run and a rule-change run before allowing a memory store to inform unattended workflows. Keep all inference and extraction costs in the denominator.
