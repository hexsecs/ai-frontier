---
type: index
title: "Agent execution and recovery"
summary: "Run tools, observe effects and recover interrupted work."
---

# Agent execution and recovery

How do agents execute tools, survive interruptions and establish what actually happened?

## Start here

[[concepts/agent-state-and-lifecycle]] introduces the state model; [[concepts/replay-idempotency-and-effect-semantics]] explains retries and effects. [[experiments/lifecycle-authority-and-retention]] tests those boundaries.

1. [[techniques/durable-agent-execution]] — Compare interrupted calls, safe replay and reconciliation.
2. [[concepts/verified-completion-vs-apparent-success]] — Distinguish a completion claim from an observed outcome.
3. [[techniques/adaptive-recovery]] — Choose repair scope and account for downstream dependencies.

[[projects/pi-pending-tool-namespaces]] illustrates an earlier boundary: a script can start before a dependency is ready, but a dependent call still needs an explicit success or failure.

## Compare implementations

| Question | Reading | Important boundary |
|---|---|---|
| What survives restart? | [[projects/openai-agents-sdk]], [[projects/planning-with-files]] | Session storage and persisted task plans recover different state; neither certifies external effects. |
| What survives restart? | [[projects/agentos]], [[projects/rivet-agents]], [[projects/openma]] | Durable session state alone does not establish exactly-once external effects. |
| What belongs in a checkpoint? | [[projects/langgraph4j]], [[projects/microsoft-conductor]] | A reducer must serialize the resulting state, not the removal command. A recovery worker must retrieve the intended artifact digest, not resolve a mutable tag again. |
| What did a failed write do? | [[projects/builderio-agent-native]] | Observed channels and explicit labels bound the verdict. |
| Is a process waiting or finished? | [[projects/receipt]] | Process-state evidence does not establish correctness of prior effects. |
| How are handoffs repaired? | [[projects/dittany]] | Local repair and contribution-graph repair are different interventions. |
| Which queue state is authoritative? | [[projects/github-agentic-workflows]] | The Git-backed transaction log owns claims; issues and boards are operator views. |
| What does continuation preserve? | [[projects/archestra-runtime]], [[projects/llama-cpp]] | Workspace recovery can start a new turn; a detached local task merely survives a client reconnect. |
| Can I reconstruct a run across processes? | [[projects/vercel-ai-sdk]] | A correlated trace orders available evidence; it does not establish downstream acceptance. |

[[projects/the-harness]] runs scoped, time-bounded skills and reactive handlers beneath slower model decisions. Its Fast and compiled Max evidence differ; verify stop behavior and scope independently.

## Limits and experiments

Use [[concepts/scoped-assurance]] to bound recovery claims. The crash-injection protocol in [[techniques/durable-agent-execution]] distinguishes duplicate effects, lost effects and explicitly unknown outcomes. Consult [[topics/security-and-authority]] for the authority a resumed agent should receive.


## Checkpoint scope and intervention evidence

[[projects/heragent]] tests semantic setup-block rollback against command- and script-level recovery, while [[projects/toolpulse]] tests runtime tool-use cues. The first reports higher environment-setup success in its benchmarks; the second reports substantial changes in agent responses but aggregate patch success close to baseline ([HerAgent](https://arxiv.org/abs/2611.18443), [ToolPulse](https://arxiv.org/abs/2611.19275)). These are distinct acceptance targets; see [[techniques/adaptive-recovery]] for the scoped comparison.

## Reusable executable procedures

[[projects/agent-behavior-as-code]] separates model-authored procedure design from deterministic execution and uses changed-input checks before reuse. [[techniques/deterministic-workflow-reuse]] distinguishes parameterized programs from replayed browser sequences and other constrained execution methods.

## Skill drift and recovery cost

[[projects/when-agent-skills-go-stale]] tests checks replayed against changed environments before reusing a stored skill. This is a different failure boundary from process restart: an uninterrupted agent can repeatedly execute an obsolete but syntactically valid procedure. See [[techniques/agent-skills-and-memory]] for selective repair and fallback.


[[projects/microsoft-agent-framework-python-123]] distinguishes atomic internal writes and execution-scoped completion from externally verified effects; [[projects/novelmaker-agent-tool-message-repair]] preserves historical tool messages while repairing malformed outbound requests. These mechanisms differ from replaying a remote effect; see [[techniques/durable-agent-execution]].

[[projects/holon]] and [[projects/copilot-sdk]] illustrate separate runtime concerns: recovery-before-dispatch and parent/subagent idle-event ordering. Neither release proves remote-effect reconciliation; [[techniques/durable-agent-execution]] explains the different failure windows.

[[presentations/next-new-thing-open-source-tools|The Next New Thing’s workspace examples]] illustrate a complementary choice: put design intent in a reusable file and run experiments away from the daily workstation. Neither a portable brief nor a disposable machine certifies that an external effect succeeded or was undone.

### Who controls acceptance during controller search?

[[projects/acta-controller-tuning]] separates the editable controller from the fixed evaluator. The example is simulation-bound; it motivates checking that a successful candidate cannot redefine its own acceptance test.

### Can this history actually be replayed?

[[projects/microsoft-agent-framework-python-123]] distinguishes complete stateless replay inputs from reuse of completed tool results on retry. Neither alone certifies an external effect whose acknowledgment was lost.

### Is this the same workspace?

[[projects/openhands-agent-canvas]] documents a notice for sandbox replacement. Check both the notice and which local artifacts actually survived.

- [[projects/kvm-lab-instrument-agents]] — Treat legacy GUI automation as software control, not physical assurance. Compare [[techniques/embodied-and-scientific-agents]].

- [[projects/crewai]] — Preserve the effects that preceded an approval pause.

- [[projects/agno]] — Keep queued intent, evidence revision and run identity distinct.

- [[benchmarks/repair-the-repair]] — Do not treat a partly successful patch as nearly done.

- [[projects/triggerdsl]] — Make future work an explicit durable obligation.

- [[projects/handoffharness]] — Recover from the current task state after a human handoff.

- [[projects/harnesscheck-interrupted-tool-calls]] — Do not equate a missing result with no effect.

- [[projects/atos-k0]] — Check whether fallback tools share effect contracts.

- [[projects/skycua]] — Route uncertain GUI decisions to slower reasoning without replaying stale targets.

- [[case-studies/mcp-sdk-protocol-migration]] — Measures dependency adoption, served protocol revision and feature implementation as separate migration outcomes.

- [[benchmarks/claim-vs-state-recovery]] — Distinguish evidence-conditioned recovery from shared stale-view consensus.

- [[projects/echocua]] — Speculate on inference without dispatching an action from an uncommitted screenshot.
