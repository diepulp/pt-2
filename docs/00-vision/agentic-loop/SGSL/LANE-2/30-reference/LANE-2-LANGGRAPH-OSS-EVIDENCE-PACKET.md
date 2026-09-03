# Lane 2 Coordination Plane — LangGraph OSS Evidence Packet

**Status:** Frozen technology-direction evidence packet (research-grounded); not an authorization to build
**Date:** 2026-09-01
**Scope:** Lane 2 coordination-plane runtime evidence for the Loyalty / RS→Loyalty `e3` exemplar
**Supersedes (technology direction only):** `LANE-2-ADK-RUNTIME-SELECTION.md` — Google ADK 2.0 is retained as a strategic alternative for future agent/tool composition, not as the presumptive Lane 2 runtime
**Consumes:** the Lane 2 Coordination Plane / Case Graph direction (`AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md`); external research on Google ADK 2.0 and LangGraph OSS conducted 2026-09-01 against the E3-R1..R8 admission-test criteria
**Not this document:** authorization to open the SGSL FIB's own §13 expansion gate, begin Lane 2 implementation, replace SGSL, replace the build pipeline, or displace human authority in any way

---

## 1. Decision

> **Select the MIT-licensed LangGraph OSS library as the presumptive runtime for the Lane 2 Loyalty `e3` coordination-plane exemplar.**

Lane 2 is fundamentally a typed, durable state-transition problem over governed SGSL output. LangGraph directly supplies the required generic mechanics — typed state with controlled reducers, deterministic conditional routing, fan-out/fan-in, durable checkpointers, human interrupts, restart/resume, state history, and selective replay/fork — without requiring LangGraph Platform or LangSmith.

PT-2 continues to own `CaseState`, capability contracts, field-mutation authority, eligibility predicates, human-authority semantics, convergence, evidence discipline, and semantic invalidation/reopening. **LangGraph is an embedded execution library, not an architectural authority or external control plane.**

Google ADK 2.0 remains a viable and strategically important alternative, particularly for future agent/tool composition, MCP integration, A2A exposure, and broader multi-agent deployment. Those advantages are not currently load-bearing for the bounded Lane 2 exemplar and therefore do not outweigh the closer fit of LangGraph OSS to the current E3-R1–R8 requirements.

**Neither LangSmith nor LangGraph Platform is required or authorized by this selection.**

A bespoke PT-2 graph engine remains explicitly rejected unless the exemplar demonstrates a concrete deficiency in the embedded LangGraph runtime.

> **Maxim:** Own the case semantics. Embed LangGraph OSS for the state-machine mechanics. Do not buy — or build — a control plane you do not need.

---

## 2. License Boundary — three distinct products, only one is load-bearing

| Product | License / tier | Gated? | Relevant to Lane 2? |
|---|---|---|---|
| **`langgraph` library** — graph engine, checkpointers, `interrupt()`, `Send` | MIT, free, no usage caps | No | **Yes — this is the whole selection** |
| **LangGraph Platform / Server** — packaged multi-tenant agent-hosting product with its own CLI/binary | Commercial | Yes — a LangChain Forum thread (2026) confirms the packaged server binary requires an Enterprise key to run in production, even self-hosted | No — Lane 2 is single-service, in-process; never invokes the Server binary |
| **LangSmith** — tracing/observability/eval SaaS | Freemium (5K traces/month free tier; Plus $39/user/month; Enterprise for self-hosting) | Strictly opt-in via env vars (`LANGCHAIN_TRACING_V2`, `LANGCHAIN_API_KEY`) | No — never required to construct, run, checkpoint, interrupt, or replay a graph |

**The load-bearing fact:** the Enterprise-key requirement attaches to LangGraph's *packaged server product*, not to `import langgraph`. Because Lane 2 is scoped as a control plane embedded in PT-2's own runtime — not a multi-tenant hosted agent platform — it never touches LangGraph Server. That embedding path is unrestricted MIT.

**Explicitly excluded by this selection:** LangGraph Platform/Server (no multi-tenant hosting need exists at this scope) and LangSmith (tracing/observability is optional; its absence is a debugging quality-of-life cost, not a functional one — see §5).

---

## 3. Core Primitives Actually Needed by Lane 2

Mapped directly to the runtime-selection doc's own E3-R1..R8 admission-test criteria:

| Criterion | LangGraph OSS primitive | Posture |
|---|---|---|
| E3-R1 — typed case state | `StateGraph` over `TypedDict`/Pydantic/dataclass schemas, with per-field reducers (`Annotated[list, operator.add]`) | Core, unrestricted. Explicit, inspectable merge semantics per field — not a loose dict blob. |
| E3-R2 — deterministic routing, no LLM | `add_conditional_edges()` — a plain Python predicate function over state; `add_edge()` for fixed transitions | Core, unrestricted. Zero LLM involvement required or implied by the primitive itself. |
| E3-R3 — fan-out/join | `Send("worker", {...})` dispatch + declared reducers merge results automatically | Core, unrestricted. Declared once per state field, not hand-written per fan-out site. |
| E3-R4 — durable human gate | `interrupt()` + `Command(resume=...)` | Core, unrestricted — see §5. |
| E3-R5 — restart/resume | Any checkpointer backend (`InMemorySaver`, `SqliteSaver`, `AsyncPostgresSaver`) | Core, self-hostable — see §4. |
| E3-R6 — partial reopening | `get_state_history()` + `graph.aupdate_state(thread, {...})` fork-from-arbitrary-checkpoint | Core, unrestricted — see §6. |
| E3-R7/R8 — authority preservation / build-boundary preservation | Graph is compiled from explicit node/edge Python functions before any run starts; no framework-level assumption that an LLM decides the next node | Structural discipline is still PT-2's responsibility (ADR-066 is not enforced by the framework), but nothing in the primitive set tempts a violation the way an LLM-driven agent loop would. |

No primitive beyond this table is required for the `e3` exemplar's scope.

---

## 4. Postgres Checkpointer Posture

- Backing package: `langgraph-checkpoint-postgres` (`AsyncPostgresSaver`), MIT-licensed, part of the `langchain-ai/langgraph` repo family — a separately-installable package, not a separately-licensed product.
- Persists **full checkpoint state** — `channel_values`, `channel_versions`, `versions_seen` — keyed by `thread_id`/`checkpoint_id`, not merely conversational message history.
- Self-hosted Postgres-backed resume requires no vendor account, API key, or network call to any LangChain-operated service.
- Checkpoint schema migrations exist and are actively maintained in-repo (`_migrate_checkpoint`, v1/v2→v3 channel-layout migration) — a known, handled concern, not an unaddressed risk.
- Same checkpointer requirement underlies both E3-R5 (restart/resume) and E3-R4 (human-gate durability, below) and E3-R6 (state history/reopening) — one piece of self-hosted infrastructure serves all three criteria.

---

## 5. Human-in-the-Loop (HITL)

- `interrupt()` is implemented in core (`libs/langgraph/langgraph/pregel/_loop.py`) — not a Platform or LangSmith feature.
- The only coupling is to *having a checkpointer configured at all* (any backend, including the free in-memory one): the runtime raises `RuntimeError("Cannot use Command(resume=...) without checkpointer")` if none is present. This is a checkpointing dependency, not a paid-product dependency.
- Resume is via `Command(resume=...)`; prebuilt `HumanInterrupt`/`HumanResponse` types exist for structured approve/edit/reject gate shapes, matching the case-blackboard's `pending_human_gates` concept in the Lane 2 direction doc.
- No comparable open-bug finding to Google ADK's `adk-python#3184` (a closed bug where HITL-pause failed to actually pause execution in specific custom-agent/`SequentialAgent` compositions) was found for LangGraph's `interrupt()` — this surface reads as more battle-tested in the research pass, not merely equivalently featured.
- **What is lost without LangSmith:** visual trace inspection of interrupt/resume cycles during development. Community sentiment (Latenode forum, 2026) characterizes self-hosted logging as workable — "performance remains robust without their cloud... isn't typically an issue in a production setting" — a debugging quality-of-life cost, not a functional gap.

---

## 6. Reducers / Fan-out

- Fan-out: a conditional edge returns one or more `Send(node_name, payload)` objects, dispatching parallel branch execution.
- Join: state fields declare a reducer (e.g., `operator.add`, or a custom function) once, in the schema — every fan-out that touches that field merges through the same declared rule automatically.
- This is a structural improvement over the alternative evaluated (Google ADK's `ParallelAgent`, which requires manually wrapping the parallel step in a `SequentialAgent` plus a hand-written aggregator per site, and whose result-collection order is not guaranteed deterministic per ADK's own docs).
- Maps directly to the Lane 2 direction doc's §19 fan-out/join requirement ("safe fan-out/join for independent evidence acquisition") and to case-blackboard fields like `implementation_state.observed_sites` that multiple parallel evidence-acquisition capabilities would need to populate without clobbering each other.

---

## 7. State History / Reopening

This is the criterion the original ADK selection doc named as LangGraph's specific strength, and the research pass confirmed it directly rather than by inference:

- `get_state_history()` returns the full sequence of prior checkpoints for a thread.
- `graph.aupdate_state(thread, {...})` overwrites state at an arbitrary prior `checkpoint_id`, and — confirmed in the core repo's own test suite (`test_pregel_async.py`) — this correctly removes a pending task/interrupt without executing it; a subsequent `ainvoke(None, thread)` resumes cleanly from the edited point rather than from the head of the run.
- Requires only a checkpointer (any backend) — not gated behind Platform or LangSmith.
- This is the direct implementation vehicle for the Lane 2 direction doc's §9/§18 "partial reopening" requirement: a post-build or post-proof failure can invalidate one case-state branch and let the graph resume/fork from that point, rather than requiring the entire lawful case path to rerun.
- **Comparative note:** this is precisely where the Google ADK research found the weakest match — ADK's resume model is linear (continue from the last checkpoint), with no equivalent to fork-from-arbitrary-checkpoint. LangGraph's native support here is the single strongest technical differentiator found across both research passes.

---

## 8. Explicit Exclusions

The following are **not required, not used, and not authorized** by this selection:

- LangGraph Platform / Server (packaged multi-tenant hosting binary, Enterprise-gated)
- LangSmith (tracing/observability/eval SaaS)
- Any network call to a LangChain-operated service as a precondition for constructing, running, checkpointing, interrupting, or replaying a graph
- `langchain-mcp-adapters` (a separate package; MCP is not required for the `e3` exemplar's scope and is not evaluated here)
- Any distributed/multi-worker durable execution infrastructure — that remains explicitly Lane 3 territory, not required for a single-service control plane

---

## 9. Comparative Posture vs. Google ADK 2.0 (summary)

| Criterion | ADK 2.0 | LangGraph OSS |
|---|---|---|
| E3-R1 typed state | Partial (dict-like) | Stronger (typed schemas + reducers) |
| E3-R2 deterministic routing | Strong | Equally strong |
| E3-R3 fan-out/join | Manual aggregator, non-deterministic order | Automatic via declared reducers |
| E3-R4 human gate | Native, one closed correctness bug found | Core, no comparable bug found |
| E3-R5 restart/resume | Self-hostable | Self-hostable |
| E3-R6 partial reopening | **Weak** — linear resume only | **Strong** — native fork-from-checkpoint |
| MCP | Built-in | Separate adapter package |
| A2A | Layered exposure pattern | None — not evaluated as relevant to current scope |

ADK's remaining advantages (built-in MCP, A2A exposure, multi-language, broader agent-ecosystem alignment) are real but map to Lane 3 / future-execution-graph concerns per the current explicit scoping of Lane 2 as a control plane only. They are not load-bearing against the E3-R1..R8 bar this packet evaluates.

---

## 10. Governance Caveat (unchanged from both research passes)

This packet resolves a **technology direction**, not an **authorization**. Per `agentic-harness-authority`:

- The relevant expansion gate — `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13, gating Lane 2 (coordination) and Lane 3 (execution) — is **eligible, not opened**. WS_EFFICACY's acceptance of the Lane-1 SGSL exemplar pair satisfied the named unlocking condition; it did not authorize entry.
- Entry requires a new ratified PRD/EXEC directive against that FIB's own §13.
- Neither this packet, the LangGraph research, the ADK research, nor the two prior Lane 2 direction/selection documents authorize starting implementation, opening the gate, or beginning the `e3` spike.
- This packet is evidence a future directive may cite for its technology-selection section.

---

## Sources Consulted (2026-09-01 research pass)

- `docs.langchain.com/oss/python/langgraph` — `StateGraph`, conditional-edge, and `Send` API reference
- `langchain-ai/langgraph` core repository — `libs/langgraph/langgraph/pregel/_loop.py` (`interrupt()` implementation and checkpointer coupling); `test_pregel_async.py` (state-fork/resume behavior); checkpoint migration code (`_migrate_checkpoint`)
- `langgraph-checkpoint-postgres`, `langgraph-checkpoint-sqlite` package documentation
- LangChain Forum (2026) — LangGraph Server Enterprise-key requirement for self-hosted production use
- Latenode community forum (2026) — self-hosted debugging/logging sentiment without LangSmith
- TrueFoundry, ZenML, and AgentsIndex 2026 pricing/tiering breakdowns — LangGraph/LangSmith/Platform product-boundary confirmation
- Cross-referenced against the parallel Google ADK 2.0 research pass conducted the same day (see `LANE-2-ADK-RUNTIME-SELECTION.md` for the superseded ADK-primary direction and its own admission-test findings)
