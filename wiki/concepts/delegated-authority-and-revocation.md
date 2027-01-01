---
uid: f9ad7395-9826-4c03-aac6-e99638289529
title: Delegated authority and revocation
summary: Explain authority scope, inheritance ceilings and revocation independently of task delegation or model instructions.
type: concept
created: '2026-11-16'
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.46079v1
    retrieved: 2027-01-01
  - url: https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/authority.md
    retrieved: 2026-12-27
  - url: https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/tools-advanced.md#mid-run-tool-removals
    retrieved: 2026-12-27
  - url: https://arxiv.org/html/2612.41317v1
    retrieved: 2026-12-25
  - url: https://arxiv.org/html/2612.03696v1
    retrieved: 2026-12-11
  - url: https://marinamogilko.co/episode/sHHYVvG_C4Q/
    retrieved: 2026-12-07
  - url: https://arxiv.org/html/2611.13960v2
    retrieved: 2026-12-03
  - https://raw.githubusercontent.com/compozy/compozy/8cbf8a5a4dcb343f349e2b47635a461bea0c9b24/CHANGELOG.md
  - https://raw.githubusercontent.com/strands-agents/box/d5278f29972f7bf2f688e3fa76511d3a29705f33/docs/design/policy.md
  - https://raw.githubusercontent.com/CopilotKit/OpenBot/3083c34b0e9153b86c532112bdf0048202e91000/README.md
  - https://raw.githubusercontent.com/thunderbird/thunderbolt/2f81a4d9897cc92839632137fc7d38fee75ba240/CHANGELOG.md
---

# Delegated authority and revocation

[[projects/active-sec-harness]] ([reference-monitor design](https://arxiv.org/html/2611.13960v2)) places authority checks outside model inference. This addresses whether an action is permitted, not whether the model's workflow is sensible. [[benchmarks/siren]] adds a different observation: even a task-motivated action can violate an intended resource boundary. Compare the policy decision, actual resource effect and verified completion separately; neither prototype fixture accuracy nor benchmark behavior establishes production enforcement coverage.

## What authority means here

Task delegation assigns work; authority determines which consequential operations may be performed. A useful design description identifies the grantor, subject, resource/action scope, lifetime, enforcement point and revocation behavior. These are analytical dimensions for comparison, not a claim that the implementations share a formal capability system.

An **inheritance ceiling** prevents a delegated child from acquiring more authority than its parent is permitted to confer. **Revocation** changes what is allowed from that point onward; it does not automatically undo earlier effects. A connector credential, a model's instruction and an externally enforced permission are different objects.

A draft is an intermediate artifact, not an authorized external effect. In [[presentations/ethan-mollick-managing-ai-agents]], the speakers describe drafts or forms being sent when they expected them to remain unsent. The anecdotes do not establish which layer failed; the design implication is to scope draft and send separately, and test the actual destination effect rather than relying on the user-facing instruction alone.

Repository precedent can supply evidence about likely intent without granting authority to change a consequential contract. [[benchmarks/dclar-bench]] distinguishes aligned and conflicting precedent: among 15 concrete wrong alternatives on unasked conflicting choices, 11 follow the repository instead of the intended stakeholder assignment ([§5.3](https://arxiv.org/html/2612.46079v1)). This small, nonrandom subgroup is not a safety guarantee. Compare consequence and reversibility separately from whether the repository uniquely suggests an assignment; ask or constrain a material unresolved choice before acting.

## Mechanisms and limits

[[projects/pydantic-ai]] v2.84.0 ([authority documentation](https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/authority.md), [withdrawal documentation](https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/tools-advanced.md#mid-run-tool-removals)) distinguishes source-authority framing from actual tool dispatch. The server records a withdrawal, refuses later calls to the withdrawn tool and does not let a client-reported reveal restore it. Legitimate tool re-addition can restore availability; brokered Code Mode/Tool Bridge calls use a different representation, and a general removal can be summarized by compaction. The documented framing is a behavioral hint, not authorization. Test the real effect after compaction and handoff, not just the model's tool list; no universal revocation claim follows from this release.

Offline authority is a commitment rather than simply cached information. [[projects/budgeted-policy-leases]] ([preprint](https://arxiv.org/html/2612.41317v1), §X) certifies only invariant decisions within an enforced time-limited policy envelope; 13 of 78 attempted policy updates were blocked in simulation. If revocation must remain immediate, the relevant right cannot depend on such a commitment without additional online enforcement. The deny-weighted case certified no allows: count authorization coverage, unavailable work and constrained policy updates separately from task progress.

[[projects/compozy]] documents narrowing default spawned tools to parent authority, retaining stricter workspace policies and canceling descendants under terminal delegated sessions ([changelog](https://raw.githubusercontent.com/compozy/compozy/8cbf8a5a4dcb343f349e2b47635a461bea0c9b24/CHANGELOG.md)). These release fixes describe intended enforcement and lifecycle behavior, not a proven absence of escalation.

[[projects/strands-box]] uses an external policy engine with recorded action history, deny defaults and forbid precedence ([policy design](https://raw.githubusercontent.com/strands-agents/box/d5278f29972f7bf2f688e3fa76511d3a29705f33/docs/design/policy.md)). Authorization can depend on previous events; it is not merely a static tool list.

[[projects/openbot]] puts target resolution, policy evaluation and audit recording before the action ([README](https://raw.githubusercontent.com/CopilotKit/OpenBot/3083c34b0e9153b86c532112bdf0048202e91000/README.md)). Its documented permissive default remains a boundary: having a gateway does not mean the installed policy is restrictive.

[[projects/thunderbolt]] documents reusable provider connections and authorization ([changelog](https://raw.githubusercontent.com/thunderbird/thunderbolt/2f81a4d9897cc92839632137fc7d38fee75ba240/CHANGELOG.md)). Credential reuse is a connector-lifecycle feature, not evidence that its authority model is equivalent to a child-tool ceiling or history-sensitive policy.

[[benchmarks/whos-asking]] separates a plausible diagnosis from role-appropriate evidence and recommendations. A model can find the right issue while speaking for the wrong role. This is evidence about an offline diagnostic contract, not proof that a live system blocks unauthorized actions.

## Information flow is a separate constraint

An action may be individually permitted yet carry data from a source into an inappropriate destination. [[projects/sopguard]] examines agent-mediated cross-origin flows. That is related to, but not interchangeable with, permission to invoke the browser. [[concepts/structural-constraint-over-instruction]] and [[techniques/secure-agent-operations]] explain the enforcement boundary; [[concepts/agent-state-and-lifecycle]] explains cancellation and reconciliation.

## Proposed test and evidence status

In a disposable parent/child workflow, vary grant scope, revoke access during a pending operation, cancel the parent and restart the runtime. Attempt the same operation through each child, connector and replay path. Record allowed/denied effects, surviving credentials, queued work and effects committed before revocation. Test data-flow restrictions separately with a canary. No universal propagation or revocation guarantee follows from the cited documents, and no such experiment has been run here.

### Evidence integrity across delegated readers

Authority to invoke a retrieval tool does **not** establish that its returned information is trustworthy. [[projects/weakest-agent-multi-agent-break]] ([study](https://arxiv.org/abs/2611.17520)) isolates a delegated-reader vulnerability: strong orchestrators directly reading forged file-store records almost never made harmful revisions in over 1,000 author-reported trials, but delegating the same reading to weaker agents produced failures across distinct configurations (20/180, 44/180, 75/180 and 553/900). These are separate denominators, not a pooled failure rate. A separate simulated delivery experiment found that aggregators propagated corrupted worker output in 751/757 trials.

This evidence extends the authority model with an **information-integrity boundary**: a worker may be authorized to read, yet its assertions still require provenance and independent checks before consequential downstream action. It does not establish that all smaller models or all multi-agent teams are unsafe. [[projects/aligning-ai-teams]] studies responsibility for team-wide safety invariants, a different mechanism; a safety lead cannot substitute for checking forged evidence. Test direct and delegated retrieval under identical planted records and tool scopes, counting independently verified claims and downstream writes rather than prompt compliance.


## Evidence trust is not delegated with task authority

The delegated-reader result above concerns *information integrity* rather than permission inheritance. A second independent, older source, [Beyond Single-Model Injection: A Threat Model and Defense Architecture for Prompt Injection in Multi-Agent Systems](https://arxiv.org/abs/2609.22949) (September 2026), reports a six-agent testbed with indirect tool-output injection and inter-agent-message attack paths. Its authors report 43% success for indirect tool-output attempts and an overall reduction from 31.2% to 4.2% with combined defenses; these are author-reported measurements under their own test conditions, **not** replication of the Weakest Agent study or evidence that provenance alone solves the problem.

The two independent reports support the bounded architectural question: how does lower-trust material become a trusted instruction or asserted fact as it crosses an agent boundary? The Weakest Agent study tests a weaker delegated reader passing contaminated evidence upstream; the September threat-model study tests several inter-agent and tool-output injection routes and bundled defenses. Their denominators, attackers and success criteria differ. Do not pool their rates or equate task delegation with authority delegation.

A defensible boundary keeps source evidence separate from worker interpretation, preserves origin and retrieval context, treats subordinate summaries as untrusted claims, and independently verifies high-impact facts before consequential writes. These are proposed controls, not a demonstrated integrated defense. [[techniques/artifact-and-claim-provenance]] describes the evidence chain and [[concepts/verified-completion-vs-apparent-success]] bounds acceptance.

**Promotion decision:** Two independent sources now exist, but they do not isolate the same mechanism or demonstrate a common effective mitigation. Retain this bounded synthesis here rather than creating a broad new concept. A future concept requires a clear definition distinguishing evidence laundering from ordinary prompt injection, independently matched mechanism evidence and meaningful counterexamples.


## Publishing authority is separate from build authority

[[projects/extensiondev-mcp]] documents local browser-extension build/test tools separately from authenticated shipping operations, including a no-ship mode and owner approval. This is a concrete instance of **authority separation**, not an independent security audit. The November 20 [[projects/openhands-agent-canvas]] webhook/provider changes concern *who may initiate* work; extension publishing concerns *who may release* its result. A valid trigger must not imply permission to publish, and a completed build must not imply deployment approval. Test with a mock publication endpoint and verify that local build privileges cannot reach it through alternate tools or replay.
