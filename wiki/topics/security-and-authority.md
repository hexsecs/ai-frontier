---
type: index
title: "Security and authority"
summary: "Locate enforcement boundaries and distinguish permission from instruction."
---

# Security and authority

Which actions may an agent take, where is that boundary enforced, and what happens when evidence is missing?

## Start here

[[concepts/delegated-authority-and-revocation]] introduces grant scope, ceilings and revocation. [[projects/sopguard]] concerns a separate cross-origin information-flow boundary. [[experiments/lifecycle-authority-and-retention]] specifies bounded fault injection.

1. [[concepts/structural-constraint-over-instruction]] — Distinguish model instructions from externally enforced limits.
2. [[techniques/secure-agent-operations]] — Compare concrete enforcement surfaces and their coverage.
3. [[techniques/gated-admission-and-revalidation]] — Separate tool admission from authorization of each use.

## Compare boundaries

| Boundary | Reading | Limitation to retain |
|---|---|---|
| Runtime action and network policy | [[projects/strands-box]], [[projects/openbot]] | Enforcement depends on mediated routes and configured policy. |
| Tool catalog and invocation | [[projects/toolguardian]], [[projects/a2ui-and-copilotkit]] | A trusted catalog does not prove every permitted operation is appropriate. |
| Planning before untrusted observations | [[projects/baya-compile-then-execute]] | Precompiled branches constrain adaptation as well as attacks. |
| Bounded browser actions | [[projects/fastbrowse]] | Developer-run comparisons are not independent security guarantees. |
| Execution authority versus observed behavior | [[projects/active-sec-harness]], [[benchmarks/siren]] | Policy enforcement and model compliance are distinct; neither establishes the other. |
| Measured harness behavior | [[projects/agenticbench]], [[projects/harness-matters-web-agent-security]], [[projects/cyber-model-arena]] | Results are bounded by the tested harness stages and attacks. |

[[projects/vibe-it]] binds a decision review to the actual code revision and keeps uncertain attribution visible. Verify current applicability, behavior and sharing scope independently.

## Counterevidence and experiments

[[projects/security-impact-of-coding-agent-memory-files]] bounds broad claims about instruction-bearing memory. [[projects/assuring-ai-written-software]] illustrates why a named safeguard is insufficient without evidence it ran. [[topics/verification-and-evaluation]] covers checker reliability; [[topics/agent-execution-and-recovery]] covers fail-closed recovery.

## Delegated evidence is not trusted evidence

[[projects/weakest-agent-multi-agent-break]] tests forged records reaching a strong orchestrator through weaker delegated readers. The source supports a boundary between permission to retrieve and evidence suitable for consequential decisions; [[concepts/delegated-authority-and-revocation]] explains why tool authorization alone does not validate the returned claims.

## Persistent policy text and enforcement

[[projects/values-shape-self-improving-coding-agents]] shows that short value statements in persistent instructions affect evolved coding artifacts, but permitting self-revision narrows the differences. Treat this as behavioral influence, not a security boundary; enforcement remains with external authorization and independent checks.


[[projects/extensiondev-mcp]] separates extension build/test tools from owner-approved store submission, while [[projects/openhands-agent-canvas]] documents webhook-source validation and Git-provider identity selection. These are different authorization boundaries; see [[techniques/secure-agent-operations]] for evidence limits and proposed tests.


[[projects/genfeed-content-agent]] documents approval before content publishing, whereas [[projects/sandbase-agent-harness]] advertises managed approvals and sandboxing without an independently inspected release-specific enforcement path. [[techniques/secure-agent-operations]] explains why alternate tool routes and observed destination effects must be tested before calling either boundary secure.

[[projects/ovis]] exposes per-agent browser-tool selection, a tool-availability control whose bypass resistance remains unmeasured. [[techniques/secure-agent-operations]] distinguishes that setting from enforced resource/action scope.

[[projects/browsentic]] reuses an authenticated browser through agent CLI and optional MCP routes. Session reuse does not establish authorization for each action; compare [[techniques/secure-agent-operations]].

[[projects/coding-agent-instruction-adherence]] motivates testing observable instruction compliance rather than assuming persistent policy text is enforced. Compare [[concepts/structural-constraint-over-instruction]] and the hardware acceptance limits discussed in [[projects/dr-rtl]]; neither behavioral compliance nor timing improvement establishes security enforcement.

### What can an external workflow caller do?

[[projects/dify-agent-workflows]] separates workflow launch and cancellation from backend credentials and tool limits. [[projects/vercel-eve]] distinguishes caller-specific MCP instructions, tool exposure and authorization from session replacement. Test listed tools, actual allowed calls and continuity of policy separately against mock effects.

### Does execution imply data-transfer authority?

[[projects/datasette-agent-sandbox]] separates the execution backend from tools and approvals. Test what moves into and out of a disposable session independently.

- [[projects/budgeted-policy-leases]] — Separate offline policy certification from action continuity. Compare [[concepts/delegated-authority-and-revocation]].

- [[projects/pydantic-ai]] — Separate tool withdrawal from the authority of history.

- [[benchmarks/dclar-bench]] — Separates stakeholder choice clarification from patch realization under ambiguous coding requirements.
