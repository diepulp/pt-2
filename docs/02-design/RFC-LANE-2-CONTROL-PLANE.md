---
title: "RFC — Lane 2 Coordination Plane: ADR Candidate Scope Matrix"
feature_id: lane-2-control-plane
scope_authority: docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md
scope_authority_state: ratified 2026-09-02 (§A0.1, §L)
phase: feature-pipeline Phase 2
rfc_shape: thin — candidate scoping only, NOT a design RFC
status: draft
---

# RFC — Lane 2 Coordination Plane: ADR Candidate Scope Matrix

## Why this document is thin

FIB §J marks the Scaffold optional and names the **ADR** as the next required artifact. It does not call for an RFC. The architectural direction this feature needs already exists and is bound, not re-derived here:

- `LANE-2/00-authority/AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md` — the architectural basis (§5 pattern, §7 case blackboard, §10 thin contract, §12 conditional-edge semantics, §13 judgment boundary, §14 convergence gate, §18 durability/resume, §21 evaluation criteria, §22 anti-patterns, §25 non-goals, §27 success claim)
- `LANE-2/30-reference/LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` — technology-direction evidence (**unpinned, version-relative**)
- `LANE-2/90-status/LANE-2-CONTROL-PLANE-EVIDENCE.md` — three verified findings behind §J item 2(c)–(f); evidence only, decides nothing

**This document exists for exactly one control:** the ADR Candidate Scope Matrix. That control is the one which, had it run, would have caught the failure recorded in `LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md` — PRD-095 drifting past ADR formalization straight to PRD, caught only by human intervention. Skipping Phase 2 entirely would let §J's pre-enumerated decision components reach Phase 4 unclassified against §K expansion triggers and §L deferrals.

This RFC therefore **proposes no design direction, resolves no §L GATING question, and treats no `deferred_items[]` entry as implementation input.**

---

## Two verification findings that change the candidate set

Both were produced by checking artifacts **outside** this pipeline run — the discipline the arc's own teaching point demands (*"all four defects the Lane 1 build caught in itself were found by checking the artifact against something outside the build"*).

### V-1 — CONFIRMED: the ratified envelope carries no tamper-evidence

`steward-ruling-loyalty-accrual-governance-v0.yaml` carries **five content digests** (`graph_artifact_sha`, `governance_binding_sha`, `ruling_schema_sha`, two oracle revisions). `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` carries **no `sha`, `digest`, or `hash` field anywhere** — only the version *strings* `graph_version` and `ruling_schema_version`, both nullable.

Consequence: a consumer holding a persisted envelope **cannot detect that the graph artifact moved while `graph_version` stayed `0.1.0`.** Immaterial for a live in-process call. **Material the moment Lane 2 persists an envelope** — which is precisely what this feature does. This is the concrete, verified shape of GATING question §L Q11, and it is the reason a seventh ADR candidate (D-G) exists below.

### V-2 — FALSIFIED: the six "omitted mechanical facts" are not omitted

FIB §L Q10 asks whether *"omitted mechanical facts (temporal posture, failure visibility, obligation status, recovery ownership, known fractures, sibling hazards)"* are required by the real consumer. **The premise is false for all six.** Verified against the ratified schema and the shipped code:

| Fact | Schema location | Populated by |
|---|---|---|
| `obligation_status`, `temporal_posture`, `failure_visibility`, `recovery_owner` | `$defs.governance_state`, all four **`required`**, referenced by the envelope | `service.py:344-348` — read off `build_ruling`'s ruling dict |
| `known_fractures`, `observed_sibling_hazards` | `$defs.boundary_limitations`, both **`required`**, referenced by the envelope | `service.py:372-374` |

`assembler.py:304` and `:312` pass `governance_state` and `boundary_limitations` through **verbatim** from `query_governance`.

Consequence: **§L Q10 is closable by inspection, not by PRD analysis**, and no Lane 1 re-ratification request should be raised for these six facts. Recording this here prevents the PRD from spending a cycle on a false gap and — more importantly — from routing a spurious re-ratification back to Lane 1 under §I.2.

> **Provenance note.** V-2 corrects a standing claim in the `agentic-harness-authority` skill (*"genuine coverage gap (mechanical): the regulation scalars … and hazard context … nobody enumerated them when the contract was frozen"*). The skill's adjacent tamper-evidence claim (V-1) is correct and was adopted. Cited so a later reader can see which input was verified and which was corrected.

---

## ADR Candidate Scope Matrix

FIB §J item 2 pre-enumerates six components. Verification adds a seventh that §J's list omits but §L Q11 requires at ADR level.

| ID | Candidate | Status | Containment-loop trace |
|---|---|---|---|
| D-A | `CaseState` field mutation authority | `constrained` | FIB §J.2(a), §F, §E.4, §L.3, §N Q5–Q6 |
| D-B | ADR-066 Lane 2 extension — CHECKING vs SELECTING at the coordination layer + structural no-selected-route-field rule | `in_exemplar` | FIB §J.2(b), §G, ADR-066 |
| D-C | Control-plane / runtime boundary — admissible product surface, documentation-authority rule, pinned version | `constrained` | FIB §J.2(c), §A0, §A0.1, §G, §M, §I.2 |
| D-D | Reopening semantics — semantic invalidation vs checkpoint fork; non-destructive | `constrained` | FIB §J.2(d), §L.5, §E.10, §F, §G |
| D-E | Mandatory re-evaluation trigger if the exemplar removes E3-R6 as load-bearing | `in_exemplar` | FIB §J.2(e), §L.5, §H, §F, §N Q13 |
| D-F | Lane 2 / Lane 3 execution seam | `constrained` | FIB §J.2(f), §A0.1, §G, §I.2, §N Q14, §Q |
| D-G | Semantic-snapshot identity for a persisted case | `constrained` | FIB §L.11 (GATING), §E.7, §F, §I.2 — **not in §J's list** |

**No candidate is `deferred`, `out_of_scope`, or `amendment_required`. `blocked_candidates` is empty — no Phase 2 hard stop.**

### Constrained candidates — allowed and forbidden forms

**D-A — `CaseState` field mutation authority**
- *Allowed:* define, per `e3` case-state field, an authoritative source / permitted producer / deterministic derivation rule / human-only mutation rule. Closes GATING §L Q3.
- *Forbidden:* assigning any Lane 2 component write authority over `authoritative_site`, or over any field whose authority is constitutionally a human's. Ratifying an `authoritative_site` belongs to `FIB-org-graph-governance-retrofit` §13 — a **different FIB's gate**, open and unconsumed, and not this feature's. Also forbidden: generalizing the matrix beyond the `e3` case.

**D-C — Control-plane / runtime boundary**
- *Allowed:* name the admissible import surface (which packages may be imported); state the documentation-authority rule (which documentation surface governs a runtime claim); pin an exact runtime version as the evidentiary baseline for any later insufficiency finding.
- *Forbidden:* adopting or authorizing LangGraph Platform / Server; mandating LangSmith; any hosted LangChain control-plane dependency; any generalized runtime product surface. §A0.1 accepted **embedding the OSS library as bounded mechanics for one exemplar** and left **adopting a LangGraph-style orchestration platform** deferred by SGSL §13. Crossing that line is a §K trigger, not an ADR decision.

**D-D — Reopening semantics**
- *Allowed:* decide the `e3` reopening model; require non-destructiveness — the superseded lawful path stays readable as evidence.
- *Forbidden:* a generalized replay engine (§G). Also forbidden: resolving §L Q5 in the direction "semantic invalidation alone suffices" while silently retaining the runtime rationale — that outcome must fire D-E.
- *Coupling:* D-D carries GATING §L Q5, the **highest-priority** open question. A "yes, invalidation alone suffices" answer removes E3-R6 as load-bearing and therefore **fires D-E**.

**D-E — E3-R6 re-evaluation trigger** *(amended at the Phase 2 gate, 2026-09-02)*

> If the exemplar demonstrates that **E3-R6 is not load-bearing**, the LangGraph selection MUST be re-evaluated against the remaining **E3-R1..R8** criteria **before EXEC**. The existing selection **may survive** that re-evaluation; it **may not silently persist without it**.

*Why the earlier phrasing was wrong.* An earlier draft of this RFC said E3-R6 was *"the criterion that selected LangGraph over ADK"* — echoing FIB §L Q5's own wording. That overstates the evidence and hands one criterion an artificial veto. The record does not support it:

- `LANE-2-ADK-RUNTIME-SELECTION.md`'s supersession note states LangGraph was found a closer fit *"specifically on **E3-R3 (fan-out/join) and E3-R6 (partial reopening)**"* — **two** co-dispositive criteria. Removing R6 leaves R3 standing.
- LangGraph also carried advantages on typed state and reducers (E3-R1), HITL maturity (E3-R4), checkpointing and restart/resume (E3-R5), and state history — none of which depend on R6.

*This is not a §K amendment and needs none.* FIB §J item 2(e) already specifies the operative requirement as a **"mandatory re-evaluation trigger"** — not a collapse of the rationale. §L Q5's "the criterion that selected" is characterisation inside a question row; §J is the binding instruction. The amended phrasing is strictly more faithful to §J than the sentence it replaces, and keeps the decision falsifiable in both directions.

**D-F — Lane 2 / Lane 3 execution seam**
- *Allowed:* a bounded typed handoff (`ExecutionIntent` / `ExecutionResult`) reached through a thin, replaceable adapter; a return path carrying evidence sufficient for §E.9; the rule that **execution success alone does not close a governed case**.
- *Forbidden:* selecting a Lane 3 runtime; scheduling any Lane 3 work; coupling to the internals of today's build mechanism; absorbing Lane 3 execution responsibilities into Lane 2 (§K trigger). **SGSL §13's Lane 3 subsection remains CLOSED** — §A0.1 opened Lane 2's subsection only. `LANE-3-DIRECTION-PROVISIONAL.md` is *mandatory to apply* at this seam and *non-authoritative as a document*.

**D-G — Semantic-snapshot identity for a persisted case** *(candidate added by verification, not by §J)*
- *Allowed:* decide what immutable snapshot identity a persisted case must preserve, and how a resumed case establishes whether its SGSL basis is still current — e.g. mandatory re-evaluation on resume, or another mechanism that does not require new Lane 1 fields.
- *Forbidden:* **minting digests locally inside Lane 2**, or adding fields to `SemanticMediationResult`. §I.2 is explicit: *"Lane 2 must not manufacture omitted mechanical facts or immutable semantic-snapshot identity locally… that finding must return to the appropriate Lane 1 re-ratification authority."* Any envelope shape change is a **Gate H9 re-ratification act**, never an EXEC-level fix — and there is direct precedent, since Gate H9 was already re-ratified once.
- *Why it is a candidate at all:* §J item 2 lists six components and omits this one, yet §L Q11 is GATING and routed to ADR-level authority. V-1 supplies its concrete shape. Leaving it off the matrix would let a GATING question reach the PRD unclassified — the exact drift §J exists to prevent.

---

## Decisions Required

The seven candidates above, D-A through D-G. All are approved for Phase 4 authoring.

### Seven candidates are not seven ADRs

⚠ **Phase 4 multi-decision hard stop is expected** — seven candidate decisions exceed single-ADR scope under the pipeline's own overflow heuristics, so the pipeline must surface a manifest and let the human decide decomposition and sequencing. It must not auto-decompose, auto-sequence, or collapse.

**But candidate count is not document count.** The seven fall into **four coherent architectural clusters**, and this RFC surfaces the clustering rather than implying seven documents:

| Cluster | Candidates | Architectural question |
|---|---|---|
| **A — Coordination authority** | D-A, D-B | Who may write which case-state fact, and where CHECKING ends and SELECTING begins |
| **B — Runtime / reopening** | D-C, D-D, D-E | What the embedded runtime may own, how a case reopens, and what forces re-evaluation of the selection |
| **C — Execution boundary** | D-F | How Lane 2 hands off to, and hears back from, execution — without absorbing Lane 3 |
| **D — Durable semantic identity** | D-G | What a persisted case must preserve to know its SGSL basis is still current |

That is close to the original conceptual expectation for **ADR-067** (next free number; `docs/80-adrs/` currently tops out at ADR-066): CaseState/authority · runtime boundary · reopening · execution seam / durability identity.

**Whether these become one ADR with four decision sections, or several ADRs, is a Phase-4 human decomposition decision.** This RFC does not make it.

**Observed dependency, offered as sequencing input only:** Cluster B is internally coupled — D-D carries §L Q5, and a "semantic invalidation alone suffices" resolution fires D-E, which in turn forces the comparative re-evaluation that D-C's pinned version is the evidentiary baseline for. Clusters A, C and D are independent of B and of each other.

## Non-goals of this RFC

- Proposes no `CaseState` schema (§L Q1 — PRD).
- Proposes no checkpoint placement or lifecycle (§L Q4 — EXEC, SEC-constrained; Phase 0 bars the PT-2 application database).
- Proposes no human-gate operator surface (§L Q6 — PRD/EXEC).
- Proposes no runtime integration boundary (§L Q9 — EXEC).
- Proposes no `ExecutionIntent` / `ExecutionResult` field shapes (§L Q12 — PRD).
- Resolves none of the five GATING questions; it only routes them to candidates.
- Selects no technology. §M's posture is presumptive and binds only through the ADR (§J item 2(c)).
