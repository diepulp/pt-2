# FIB-H — Lane 2 Coordination Plane `e3` Exemplar

**Status:** **RATIFIED 2026-09-02** — human scope authority, frozen for downstream design  
**Reconciled:** supersedes the two pre-ratification drafts (`-001.md`, `-001-amended.md`), retired to `archive/`. Ported from `-amended`: §L questions 10–11 and §I.2's no-local-manufacture rule.  
**Artifact type:** Feature Intake Brief — Human Scope Authority  
**Date opened:** 2026-09-01  
**Priority:** P0  
**Target decision horizon:** Lane 2 exemplar only  
**Related direction:** `AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md`  
**Technology evidence:** `../30-reference/LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` (supersedes `../30-reference/LANE-2-ADK-RUNTIME-SELECTION.md` on technology direction only; the superseded doc remains the source of the shared E3-R1..R8 admission-test criteria)  
**Consumes:** Lane 1 Software Governance Semantic Layer (SGSL) — **via the assembled `SemanticMediationResult` contract, not via direct orchestration of the three SGSL primitives** (see §I.1 and the assembler directive §9)  
**Does not authorize:** implementation, Lane 3 execution infrastructure, SGSL expansion, generalized graph runtime work, LangGraph Platform, LangSmith, A2A, or autonomous governance decisions

---

## A0. Gate anchor — the authority this FIB must enter through

This FIB is a candidate directive against **`FIB-software-governance-semantic-layer-AUTHORITATIVE` §13**, "Deferred future capabilities (this FIB's own expansion gate — Lane 2 / Lane 3)", Lane 2 subsection.

**Gate path:** `docs/00-vision/agentic-loop/SGSL/00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md` §13

**Disambiguation (mandatory):** three expansion gates exist in this arc family and two share the number "§13" in unrelated documents. Always name the FIB.

| Gate | Governs | State |
|---|---|---|
| Base-arc `FIB-constitutional-graph-steward` §16 | CI/tooling/inference items | Opened 2026-07-09, consumed once by EXEC-094 |
| `FIB-org-graph-governance-retrofit` §13 | multi-fracture scope, general validator, CI gate, drift detection, durable ledger, ratifying an `authoritative_site` | Open, unconsumed — **not this FIB's gate** |
| `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 | **Lane 2 (coordination) / Lane 3 (execution)** | **Eligible, NOT opened — this FIB's gate** |

**Unlocking condition (verbatim from §13):** *"nothing in this section may begin until the §9 exemplar pair is proven and the §10 success criteria are accepted by human review."* That condition was **satisfied 2026-09-01** by EXEC-095 WS_EFFICACY acceptance.

**Eligibility is not authorization.** §13's own closing line governs: *"'Open' means eligible for a new ratified directive, never authorized — each item still enters only through its own PRD/EXEC."* Satisfying the unlocking condition makes this gate *eligible for* the present FIB; it does not authorize entry. Only human ratification of this FIB (§L) does that.

**Acknowledged tension — read before ratifying.** §13's Lane 2 deferred list names, verbatim: *"case checkpointing, concurrency management, convergence detection; any agent scheduler or generic workflow engine; **a LangGraph-style orchestration platform**."* The direction this FIB carries (§M) is an embedded LangGraph runtime. This FIB does not treat that as self-authorizing. The distinction asserted — and which ratification must explicitly accept or reject — is between **adopting a LangGraph-style orchestration platform** (deferred) and **embedding the OSS library as bounded mechanics beneath PT-2-owned coordination semantics for one exemplar** (what §M proposes). If the ratifying human does not accept that distinction, this FIB fails at §L and no Lane 2 work proceeds.

### A0.1 Ratification outcome — the gate is now OPEN (2026-09-02)

| Act | Outcome |
|---|---|
| §M distinction (embedded MIT OSS library as bounded mechanics **vs** adopting a LangGraph-style orchestration platform) | **ACCEPTED** — the embedding path is authorized for this one exemplar; the platform path remains deferred by SGSL §13 and is a §K trigger |
| §L human approval | **GRANTED** — see §L |
| `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13, Lane 2 subsection | **OPENED by this ratification.** Per §A0 above, *"Only human ratification of this FIB (§L) does that"* |
| Scope of the opening | **This FIB only.** Lane 3's §13 subsection remains closed. §13's closing line still governs every future item: *"'Open' means eligible for a new ratified directive, never authorized"* |

**What ratification did NOT do:** it did not declare the §Q proof oracle (still REQUIRED and undeclared — blocks the PRD, not the pipeline), close any §L GATING question, or authorize any capability beyond the single Loyalty / RS→Loyalty `e3` exemplar.

---

## A. Feature identity

**Feature name:**  
Lane 2 Coordination Plane — Loyalty / RS→Loyalty `e3` Exemplar

**Feature ID / shorthand:**  
`FIB-H-L2-E3-COORDINATION-001`

**Related wedge / phase / slice:**  
Agentic Harness Lane 2 / first bounded case-graph exemplar

**Requester / owner:**  
Product / Architecture

**Date opened:**  
2026-09-01

**Priority:**  
P0

**Target decision horizon:**  
First Lane 2 exemplar only. No generalized coordination-plane rollout is authorized by this brief.

---

## B. Operator problem statement

The remediation harness currently coordinates specialized capabilities primarily through staged artifact handoffs and linear progression. That posture becomes brittle when a governed case contains contested authority, incomplete implementation evidence, independent investigations, conflicting findings, required human judgment, or post-build evidence that invalidates only part of an earlier conclusion.

The Lane 2 `e3` exemplar must prove that one bounded remediation case can maintain a shared durable case state, activate only the capabilities currently eligible to act, suspend for explicit judgment where required, resume without reconstructing the case from conversational history, converge into the existing deterministic build machinery, and reopen only the affected reasoning path when later evidence invalidates a prior conclusion.

---

## C. Pilot-fit / current-slice justification

Lane 1 SGSL changes the starting condition of the harness: governed meaning is no longer expected to arrive primarily as Steward prose. SGSL exposes typed semantic results that can be consumed programmatically.

The next unresolved problem is therefore coordination:

> How should one governed remediation case progress when multiple bounded capabilities, implementation evidence, human authority, and post-build proof must interact without turning the coordinator into a new source of architectural truth?

The Loyalty / RS→Loyalty `e3` seam is the first bounded exemplar for proving that coordination model.

This slice belongs now because the coordination semantics should be proven before the harness expands into a generalized execution graph, distributed agent architecture, or native graph engine.

---

## D. Primary actor and operating moment

**Primary actor:**  
Architecture / remediation operator supervising the agentic harness

**Supporting actors:**  
Bounded specialist capabilities, SGSL, authorized human decision-maker, deterministic build pipeline

**When does this happen?**  
During pre-build remediation analysis, convergence review, and post-build proof for a governed cross-context case.

**Primary surface:**  
Lane 2 case state / coordination harness

**Trigger event:**  
A governed remediation case is admitted from SGSL and cannot lawfully proceed as a simple linear handoff because one or more of the following is present:

- unresolved authority;
- incomplete implementation evidence;
- independent evidence-acquisition paths;
- contradictory specialist findings;
- a required human judgment gate;
- a later finding that invalidates only part of the prior reasoning path.

---

## E. Feature Containment Loop

1. A Loyalty `e3` remediation case is opened → the system creates one typed, durable case state with stable case identity.
2. SGSL evaluates the governed seam → the system records the typed SGSL result, evidence references, provenance, limitations, and human-decision posture without reinterpreting or promoting Lane 1 semantic authority.
3. Lane 2 evaluates deterministic eligibility predicates over current case state → only capabilities whose prerequisites are satisfied become eligible; blocked capabilities remain explicitly blocked.
4. Independent evidence-acquisition paths are activated where safe → each capability may write only the case-state fields it is authorized to produce.
5. Parallel findings rejoin through explicit state-merge rules → contradictions, missing evidence, unresolved questions, and competing implementation sites remain explicit rather than being flattened into narrative synthesis.
6. If authority or judgment is required → the case suspends with the pending human gate, relevant evidence, and required authority preserved durably.
7. When human input or new evidence arrives → the case resumes against the same durable case state and deterministic eligibility is recalculated.
8. When the case satisfies its convergence predicate → Lane 2 produces bounded execution intent and hands control to the existing deterministic build pipeline.
9. Post-build proof re-evaluates the governed case → conformant cases may close; failed proof identifies which prior claim, evidence dependency, or remediation assumption is invalidated.
10. Lane 2 marks only dependent case state stale or unresolved → deterministic eligibility reactivates only the affected reasoning path while unaffected lawful findings remain intact.

---

## F. Required outcomes

- One Loyalty `e3` remediation case can be represented by a typed durable case state rather than by an agent transcript or prose handoff chain.
- SGSL remains the semantic authority interface; Lane 2 does not reconstruct governance meaning from raw graph topology, scattered artifacts, or model interpretation.
- Capability progression is determined by explicit eligibility and blocking rules where the state permits deterministic routing.
- At least one real fan-out / join path is proven against independently produced case-state contributions.
- Field mutation authority is explicit: each case-state field has an authoritative source, permitted producer, deterministic derivation rule, or human-only mutation rule.
- At least one human interrupt / restart / resume path is proven if the exemplar reaches a judgment gate.
- Process restart does not require rebuilding the case from agent conversation history.
- A later invalidation can reopen an affected reasoning path without rerunning the entire lawful case.
- Convergence is a predicate over case state and obligations, not merely “all nodes executed.”
- Convergence hands bounded intent to the existing build pipeline; Lane 2 does not become a generalized execution engine.
- The exemplar produces sufficient evidence to decide whether the selected embedded OSS runtime is adequate for Lane 2 without native graph infrastructure.

---

## G. Explicit exclusions

- No generalized PT-2 graph engine.
- No native PT-2 workflow scheduler.
- No native checkpoint manager unless a later ratified artifact proves an unavoidable framework deficiency.
- No generalized replay engine.
- No generalized multi-case scheduler.
- No distributed worker orchestration.
- No Lane 3 durable execution engine.
- No replacement, amendment, or expansion of SGSL semantics.
- No reopening of the constitutional / organism graph model.
- No autonomous super-agent that synthesizes governance authority.
- **No LLM-selected governance routing — unconditionally.** (Corrected 2026-09-01. An earlier draft read "…where deterministic eligibility can decide," whose trailing clause implied that LLM selection becomes available wherever deterministic eligibility cannot decide. **ADR-066 admits no such carve-out.** The CHECKING/SELECTING boundary is not conditioned on whether a deterministic alternative exists. Where deterministic eligibility cannot decide, the only lawful routes are a **human judgment gate** or the **`constitutional-graph-steward` worker skill** — never an LLM inside the coordinator.)
- **No `CaseState` field capable of holding a Lane-2-selected governance route.** The Lane 1 boundary is enforced *structurally*, not conventionally: `evaluate_seam`'s shipped result type has no field able to hold a selected route — not a null one, not a validated-empty one. Lane 2 inherits that standard: the absence must be structural in the `CaseState` schema, not a prose promise. Downstream ADR/PRD must state where this is enforced.
- **No ranking, ordering, scoring, or tie-breaking of `observed_competing_sites`, and no inference of an `authoritative_site`** from code topology, call counts, recency, prose, or model judgment (ADR-065; SEC threat T1 authority capture). Competing sites are recorded and left unranked. Ratifying an `authoritative_site` is a separate human act reserved to `FIB-org-graph-governance-retrofit` §13 and is **not** in this FIB's scope.
- **No collapse of `observation_status` and `authority_status` into a single "is it settled?" value** anywhere in `CaseState` (ADR-065 — these are independent dimensions).
- No LangGraph Platform / Server dependency.
- No mandatory LangSmith dependency.
- No hosted LangChain control-plane dependency.
- No A2A architecture.
- No new MCP topology unless separately authorized.
- No distributed specialist-agent deployment.
- No generic agent registry.
- No generalized workflow observability product or replay UI.
- No expansion beyond the Loyalty / RS→Loyalty `e3` exemplar without a successor FIB or approved amendment.
- No replacement of the existing deterministic build pipeline.

---

## H. Adjacent ideas considered and rejected

| Idea | Why it came up | Why it is out now |
|---|---|---|
| Build a native PT-2 graph engine | Lane 2 is graph-shaped and requires checkpoints, routing, fan-out, HITL, and reopening | Generic graph execution is not differentiated PT-2 value. The selected OSS direction already supplies the needed mechanics. Native infrastructure is deferred unless the exemplar proves a concrete deficiency. |
| Use Google ADK 2.0 as the Lane 2 runtime | Strong deterministic graph redesign, built-in MCP, broader agent ecosystem, A2A trajectory | Technically viable, but the current exemplar is a typed durable state-transition problem. LangGraph OSS currently maps more directly to the E3-R1..R8 needs, especially typed reducers, checkpoint history, HITL, and partial reopening. |
| Adopt LangGraph Platform / Server | Packaged runtime and hosting could reduce operational setup | The exemplar is single-service and embedded. The commercial server product is unnecessary for the bounded Lane 2 control plane. |
| Make LangSmith mandatory | Provides tracing and visual debugging | Observability convenience is not a functional requirement for `e3`. Lane 2 must remain operable without a vendor SaaS dependency. |
| Treat checkpoint time-travel as the Lane 2 reopening model | LangGraph supports history, update-state, fork, and replay | Reopening is primarily a PT-2 semantic invalidation and eligibility operation. Runtime replay is supporting machinery, not governance semantics. |
| Introduce A2A now | Future independently deployed specialist agents may benefit from it | Distributed agent communication is not required for the in-process Loyalty exemplar and would enlarge Lane 2 toward future execution concerns. |
| Let an LLM orchestrator decide what happens next | Common multi-agent architecture pattern | Rejected because Lane 2 must preserve authority boundaries. Deterministic state should drive eligibility wherever possible; specialists reason only inside bounded capabilities. |

---

## I. Dependencies and assumptions

### I.1 Blocking prerequisite — the semantic-mediation assembler (**SATISFIED 2026-09-02**)

✅ **This FIB's semantic intake is available.** EXEC-096 `GATE_COMPLETION` was **SIGNED — PASS on 2026-09-02** (`docs/00-vision/agentic-loop/SGSL/90-status/EXEC-096-completion-review.md`, sign-off block §7; commit `55fbcdc8`). The table below is retained as the pre-clearance record; the *rule* it establishes remains binding.

Lane 2's intake surface is **not** the three SGSL primitives. `POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` **§9** makes the assembled contract a *hard prerequisite for Lane 2 implementation*, and prohibits the alternative verbatim:

> Lane 2 SHALL consume the assembled SGSL contract rather than independently orchestrating SGSL primitives. […] The latter would leak semantic-composition responsibility into the coordination plane and allow Lane 2 to become **an accidental second SGSL**.

Accordingly:

| Fact | State (verified 2026-09-01) |
|---|---|
| `query_governance` / `evaluate_seam` / `get_evidence` | **Live** — `tools/organism-graph/sgsl/{service,evidence}.py`. Callable, but **not Lane 2's normal intake** |
| `SemanticMediationResult` shape | **Ratified** via Gate H9 (re-ratified once) — `../../40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml` |
| Assembler (`sgsl/assembler.py`, `semantic_mediation()`) | ~~Built but NOT accepted~~ → **ACCEPTED 2026-09-02** |
| EXEC-096 build state | ~~`status: blocked`~~ → **CLOSED, `GATE_COMPLETION` signed PASS** |
| Blocking finding | parity AC-5 RED: `assembler.py contains a write/mutation call site: 'open('` (`assembler.py:181` — a *read* of the ratified schema; AC-5's substring scan cannot distinguish read from write). **Disposition: AWAITING HUMAN RULING** |
| Canonical test state | `python3 test_sgsl_parity.py` → **exit 1, RED 10/11**; `test_sgsl_assembler.py` → exit 0, GREEN 8/8 |

**Consequence — CLEARED.** The dispatch bar (*"no Lane 2 PRD or EXEC may be dispatched until EXEC-096 reaches `GATE_COMPLETION` by human ruling"*) is satisfied. The re-check obligation survives it: downstream artifacts must still verify §E step 2 and §N questions 1–2 against the **accepted** assembler shape rather than against this FIB's 2026-09-01 description of it.

**Test-runner rule (inherited defect, binding on all downstream Lane 2 artifacts).** The SGSL test modules `return` a failure list rather than asserting. Under `pytest` they report **false green** (`PytestReturnNotNoneWarning`); only the canonical script runner (`python3 test_*.py`, checked by exit code) is authoritative. Any Lane 2 PRD/EXEC gate MUST specify the script runner and exit code, never a pytest pass count.

### I.2 Remaining dependencies and assumptions

- The provisional Lane 2 Coordination Plane / Case Graph direction remains the architectural basis for this exemplar.
- The Loyalty / RS→Loyalty `e3` seam is accepted as the first bounded Lane 2 case.
- The LangGraph OSS evidence packet is accepted as technology-direction evidence, not implementation authority. Its claims are **unpinned and version-relative**; they become facts only once re-verified against the pinned runtime (ADR item 2(c)).
- `semantic_mediation(...)` is the sole Lane 2 SGSL consumer boundary for the exemplar unless a future ratified Lane 1 change explicitly revises that contract. *(ported from the `-amended` draft)*
- The currently ratified `SemanticMediationResult` may be sufficient for the `e3` case, but **Lane 2 must not manufacture omitted mechanical facts or immutable semantic-snapshot identity locally.** If downstream design determines that currently absent mechanical facts or digests are required, that finding must return to the appropriate Lane 1 re-ratification authority. *(ported from the `-amended` draft)*
- `../30-reference/LANE-3-DIRECTION-PROVISIONAL.md` is **mandatory to apply** for the Lane 2 / Lane 3 seam, while remaining **non-authoritative as a document**: it selects no Lane 3 runtime, schedules no Lane 3 work, and does not open `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13's Lane 3 subsection. Its anti-scope list elaborates §K's existing expansion trigger.
- The selected runtime may be embedded directly in PT-2 without LangGraph Platform / Server or LangSmith.
- A self-hosted checkpointer may be used for durable case execution if required by downstream design.
- PT-2 owns `CaseState`, capability contracts, field-mutation authority, eligibility predicates, convergence, human-gate semantics, evidence discipline, and invalidation rules.
- Specialist capabilities remain bounded; Lane 2 coordinates them but does not absorb their authority.
- Existing deterministic build machinery remains the execution destination after convergence.
- Runtime selection does not itself authorize implementation; normal pipeline governance remains required.
- Any required code-topology or blast-radius analysis must be treated as observed implementation evidence, not architectural authority.

---

## J. Downstream artifact sequence — REQUIRED vs optional

⚠ **The ADR is REQUIRED, not conditional.** The generic feature-pipeline's Phase 4 is labeled "ADR (if needed)" — a judgment-triggered soft gate with no detector behind it. That gate has **already failed once inside this same SGSL sub-arc**: PRD-095 drifted past ADR formalization straight to PRD, and the miss was caught only by human intervention, not by the pipeline or the audit (recorded in `../90-status/LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md`). Lane 2 carries four decision-shaped items that are constitutional-identity-adjacent (FIB §15 territory), so the soft trigger is pre-fired here by this FIB and may not be re-litigated downstream as "not needed."

| # | Artifact | Status | Why |
|---|---|---|---|
| 0 | **Human ratification of this FIB** (§L) | ✅ **DONE 2026-09-02** (§A0.1) | Nothing proceeds without it; §A0's LangGraph-vs-§13 tension must be explicitly accepted or rejected here |
| 1 | **EXEC-096 `GATE_COMPLETION`** (human ruling on parity AC-5) | ✅ **DONE 2026-09-02** — signed PASS | Assembler directive §9; see §I.1. Lane 2 has no lawful semantic intake until this closes |
| 2 | **ADR — Lane 2 coordination boundary** | **REQUIRED — next** | Must freeze: (a) `CaseState` **field mutation authority**; (b) the **ADR-066 Lane 2 extension** (CHECKING vs SELECTING at the coordination layer + the structural no-selected-route-field rule); (c) the **control-plane / runtime boundary** — not only what the embedded library may and may not own, but the **admissible product surface** (which packages may be imported; Platform/Server, client SDK, and tracing-SaaS coupling denied), the **documentation-authority rule** (which documentation surface governs a runtime claim), and a **pinned runtime version** as the evidentiary baseline for any later insufficiency finding; (d) **reopening semantics** (semantic invalidation vs checkpoint fork), including that reopening be **non-destructive** — the superseded lawful path stays readable as evidence; (e) the **mandatory re-evaluation trigger** if the exemplar removes E3-R6 as load-bearing; (f) the **Lane 2 / Lane 3 execution seam** — convergence emits a bounded typed handoff reached through a thin, replaceable adapter rather than coupling to today's build mechanism; the return path is a typed result carrying evidence sufficient for §E.9; and **execution success alone does not close a governed case**. Authored by the feature pipeline (Phase 4), not ahead of it. Supporting evidence for (c)–(f): `../90-status/LANE-2-CONTROL-PLANE-EVIDENCE.md` |
| 3 | **SEC note** | **REQUIRED** | Lane 2 introduces a new persistent store holding governance-derived state. Threats to assess: checkpoint-as-shadow-governance-database; forged/replayed human-gate decisions on resume; write authority over the checkpoint; filesystem-access posture for `sgsl/`-adjacent modules (the live AC-5 question). Precedent: `SEC-NOTE-ORG-GRAPH-RETROFIT.md` |
| 3b | **§Q proof oracle — frozen** | **REQUIRED before PRD drafting begins** | Post-ratification directive, 2026-09-02: draft the predicates **while the ADR is being completed**, not after it. Rationale: freezing the oracle ahead of the PRD stops the PRD from designing its own success test once the implementation shape is visible — the same failure mode §Q already guards against one level down, at the test-suite level. §Q remains lawfully undeclared until this point and does **not** block the ADR |
| 4 | **PRD** — bounded `e3` coordination exemplar | REQUIRED | Must close the four gating questions in §L before drafting |
| 5 | **EXEC-SPEC** | REQUIRED | Workstreams + human gates |
| — | Scaffold | **Optional** | The direction doc + evidence packet already discharge the scaffold's usual role; EXEC-096 skipped both scaffold and PRD with explicit approval |

Later, and only after exemplar proof:

- Successor Lane 2 capability expansion.
- Reassessment of stronger durable execution only if future Lane 3 requirements justify it.

---

## K. Expansion trigger rule

This FIB must be amended if any downstream artifact proposes:

- a second remediation case beyond Loyalty / RS→Loyalty `e3`;
- a generalized coordination framework or reusable runtime product;
- native graph/runtime infrastructure not required by a demonstrated LangGraph limitation;
- LangGraph Platform / Server adoption;
- mandatory LangSmith use;
- distributed agent execution;
- A2A introduction;
- new MCP architecture;
- cross-case scheduling;
- Lane 3 execution responsibilities inside Lane 2;
- changes to SGSL authority, semantics, or ownership;
- graph mutation of constitutional knowledge;
- model-driven route selection where deterministic eligibility is available;
- new human authority behavior not represented in the containment loop;
- new operator-visible surfaces unrelated to supervising the case;
- generalized replay, observability, or workflow-management UX.

---

## L. Scope authority block

**Intake version:**  
v0

**Frozen for downstream design:**  
**Yes — ratified 2026-09-02.** Downstream artifacts conform to this text; changing it requires the §K amendment path.

**Downstream expansion allowed without amendment:**  
No

**Open questions — five are GATING (must close before the PRD is drafted), seven are deferrable:**

| # | Question | Disposition |
|---|---|---|
| 1 | Exact `CaseState` field schema for the `e3` exemplar. | Deferrable — PRD content |
| 2 | Which fields are projected from SGSL, and which remain semantically owned by Lane 1. | **GATING** — this is the ADR-066/ADR-065 boundary in concrete form. Belongs in the ADR, not the PRD |
| 3 | Exact ownership / mutation matrix for each case-state field. | **GATING** — constitutional-identity-adjacent (who may write which governance-derived fact). FIB §15 routes such questions to a human; it may not be settled implicitly inside a PRD |
| 4 | Exact persistence placement and lifecycle for checkpoints. | Deferrable — EXEC content (SEC note constrains it) |
| 5 | Whether semantic invalidation alone satisfies `e3` reopening, or whether checkpoint fork/replay is required in one proof case. | **GATING — highest priority.** This is the **E3-R6 criterion that selected LangGraph over ADK**. If semantic invalidation alone suffices, the runtime rationale weakens materially and the technology direction must be revisited *before* the PRD, not after |
| 6 | Exact human-gate operator interaction surface. | Deferrable — PRD/EXEC |
| 7 | Exact convergence predicate fields and failure disposition. | **GATING** — the direction doc (§14) already had to revise its first convergence shape for over-prescribing a governance outcome; convergence is a decision, not a requirement |
| 8 | Exact relationship between post-build SGSL re-evaluation and branch invalidation. | Deferrable — PRD |
| 9 | Exact runtime language/package integration boundary inside PT-2. | Deferrable — EXEC |
| 10 | Whether the currently ratified `SemanticMediationResult` is sufficient for a durable `e3` case, including whether omitted mechanical facts (temporal posture, failure visibility, obligation status, recovery ownership, known fractures, sibling hazards) are required by the real consumer. | Deferrable — PRD; a negative finding routes back to Lane 1 per §I.2, never filled in locally. Pairs with §N Q16 *(ported from `-amended`)* |
| 11 | What immutable semantic-snapshot identity a persisted case must preserve so a resumed case can establish whether its SGSL basis is still current (exact graph/binding/schema digests, mandatory re-evaluation on resume, or another ratified mechanism). | **GATING — confirmed by the scope authority 2026-09-02.** Once `SemanticMediationResult` becomes durable case state, semantic-snapshot identity stops being an implementation detail: a resumed case needs a defensible answer to *"what governed state was this reasoning based on?"* That belongs with the ADR-level authority/identity decisions, not invented in the PRD. *(ported from `-amended`; disposition assigned at reconciliation, affirmed on review)* |
| 12 | Exact `ExecutionIntent` / `ExecutionResult` field shapes for the `e3` exemplar, bounded to what the current build path actually needs. | Deferrable — PRD; §J item 2(f) freezes that the seam exists and what it may not do, never its contents |

**Human approval / sign-off:**  
**GRANTED 2026-09-02** by the human scope authority, including explicit acceptance of the §M embedded-library-vs-platform distinction — see §A0.1.

---

## M. Technology Direction Boundary

This FIB does not select technology by itself.

The current technology-direction evidence establishes the following presumptive posture for downstream design:

```text
PT-2 / SGSL semantics
        ↓
PT-2-owned CaseState
eligibility / authority / convergence / invalidation
        ↓
embedded LangGraph OSS runtime
        ↓
bounded specialist capabilities / human gates
        ↓
existing deterministic build pipeline
```

The runtime may provide:

- graph execution;
- conditional edges;
- fan-out / fan-in;
- field reducers;
- checkpoint persistence;
- interrupt / resume;
- state history;
- selective replay / fork mechanics.

The runtime may not own:

- governance truth;
- authority resolution;
- constitutional mutation;
- convergence meaning;
- semantic invalidation rules;
- build authorization.

Neither LangGraph Platform / Server nor LangSmith is required or authorized by this FIB.

**Downstream binding.** The boundary above is not self-executing. §J item 2(c)–(f) requires it be frozen in the Lane 2 ADR before EXEC implementation begins.

---

## N. Exemplar Admission Questions for Downstream Design

Before PRD / EXEC implementation may be considered ready, downstream design must answer:

1. What is the minimum durable `CaseState` required to represent the `e3` case?
2. Which fields are projected from SGSL, and which remain semantically owned by Lane 1?
3. Which capabilities are eligible under which state predicates?
4. Which capabilities may execute concurrently?
5. What exact reducer / merge rule applies to every multiply-produced field?
6. Which fields may only be written by a human authority or designated specialist authority?
7. What constitutes a blocking contradiction?
8. What exact state constitutes convergence?
9. What is persisted when the case pauses for human judgment?
10. What happens after process restart?
11. What state becomes stale when post-build evidence invalidates an earlier conclusion?
12. How is selective reopening proven without rerunning unaffected lawful work?
13. What evidence would demonstrate that LangGraph OSS is insufficient and justify reconsidering the runtime?
14. What prevents Lane 2 from assuming Lane 3 execution responsibilities?

---

## O. Success Boundary

The `e3` exemplar is successful when one real governed case can demonstrate the complete bounded coordination loop:

```text
SGSL governed result
        ↓
durable typed case
        ↓
deterministic eligibility
        ↓
bounded capability fan-out
        ↓
controlled join
        ↓
human gate if required
        ↓
resume
        ↓
convergence
        ↓
existing build pipeline
        ↓
post-build proof
        ↓
targeted semantic reopening or closure
```

Success does **not** require proving a generalized coordination platform.

Success does **not** require proving distributed execution.

Success does **not** require proving every specialist capability.

Success does **not** require LangGraph Platform, LangSmith, A2A, MCP expansion, or a native PT-2 graph engine.

The exemplar proves only that the Lane 2 coordination model is viable for one bounded governed case.

---

## P. Governing Principle

> **Lane 1 resolves meaning. Lane 2 coordinates case progression. Lane 3 executes work.**

For this exemplar:

> **Own the case semantics. Embed the minimum OSS graph machinery required to prove them. Do not let runtime capability become new architectural authority.**

---

## Q. Proof oracle (REQUIRED — currently undeclared)

All three prior arcs proved against an **external oracle read directly**, never against their own test suite:

| Arc | Oracle | Result |
|---|---|---|
| Base arc | `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 | 4/4 predicates, accepted 2026-07-09 |
| Governance retrofit | `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 + the base oracle | 4/4 AC-5 predicates, accepted 2026-08-13 |
| SGSL Lane 1 | both pre-Lane-1 oracle rulings, read directly | 11/11 parity + oracle-congruence check that forced a Gate H9 re-ratification |

**This FIB declares no oracle. That must be closed before the PRD.** The arc's own recorded teaching point applies directly:

> All four defects the Lane 1 build caught in itself were found by checking the artifact against something **outside** the build — never by the mechanical test suite passing. A test suite that only checks itself against itself has a blind spot exactly the size of what it forgot to assert.

This was demonstrated live during this FIB's review: the SGSL test modules report **19/19 green under `pytest`** while the canonical script runner exits 1 at **RED 10/11** — because those tests `return` a failure list instead of asserting. A Lane 2 exemplar that proves itself only against its own harness would reproduce exactly that blind spot.

The Lane 2 oracle must be an independent statement of what correct coordination *looks like* for `e3` — candidate basis: the direction doc §21 evaluation criteria and §27 success claim, restated as externally-checkable predicates before the build runs, not after.

**Ratifier's framing of the hypothesis the oracle must be able to falsify (2026-09-02):**

> Can `semantic_mediation(e3)` produce a small, durable, governed coordination path to bounded
> execution intent — and can successful execution return without being mistaken for governed
> resolution?

Both halves are load-bearing. The first is falsified by §O's "evidence against" list — a large
generic routing system, a policy DSL, or state machinery whose only achievement is reconstructing
what the static Steward ruling already made obvious. The second is falsified by any case that
closes on a successful execution result alone, which is why `D-R8` states it as a boundary and the
oracle must **check** it rather than assert it.

---

## R. Anchored authorities and artifact map

Paths re-verified on disk **2026-09-02**, after the Lane 2 folder was reorganized into the arc taxonomy (`00-authority` / `10-requirements` / `20-plans-briefs` / `30-reference` / `40-deliverables` / `90-status`). Higher rows win on conflict.

**Gate and judgment authority**

| Artifact | Path | Role |
|---|---|---|
| SGSL FIB §13 | `../../00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md` | **This FIB's gate** (see §A0) |
| ADR-066 | `docs/80-adrs/ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md` | CHECKING vs SELECTING judgment boundary — binds §G |
| ADR-065 | `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md` | `observation_status` ⟂ `authority_status`; no site invention/ranking |
| ADR-064 | `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md` | Ruling contract is **v0.1.0** (31 required fields). Any `CaseState` projecting ruling fields targets v0.1.0, **never** the archived v0.0 |
| Assembler directive §9 | `../../00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` | Hard Lane 2 prerequisite — see §I.1 |
| FIB §15 human-authority boundary | base-arc FIB | Constitutional-identity questions route to a human |

**Contract and delivery**

| Artifact | Path |
|---|---|
| Ratified `semantic_mediation` contract | `../../40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml` |
| Gate H9 ratification record | `../../00-authority/SEMANTIC-MEDIATION-SCHEMA-RATIFICATION-RECORD.md` (note: in the SGSL arc's `00-authority/`, not `90-status/`) |
| PRD-095 / EXEC-095 (Lane 1) | `docs/10-prd/PRD-095-sgsl-e3-exemplar.md`, `docs/21-exec-spec/EXEC-095-sgsl-e3-exemplar.md` |
| EXEC-096 (assembler, **CLOSED — `GATE_COMPLETION` signed PASS 2026-09-02**) | `docs/21-exec-spec/EXEC-096-sgsl-post-lane1-assembler.md`; completion review `../../90-status/EXEC-096-completion-review.md`; checkpoint `.claude/skills/build-pipeline/checkpoints/SGSL-POST-L1-ASSEMBLER.json` |
| Lane 1 precis | `../../90-status/PRD-095-PRECIS.md` |
| Implementation-reality correction | `../../00-authority/FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` — precedent for narrowing an over-broad starting assumption; directly analogous to §I.1's correction |

**Tooling (read-only dependencies)**

`tools/organism-graph/sgsl/` — `contract.py`, `service.py`, `evidence.py`, `derivation.py`, `assembler.py` · `validate_governance.py` (C5 named owner; `assert_exemplar_scope()` refuses any edge but `e3` **at runtime** — relevant to §K: widening means opening a gate, never editing this guard) · canonical test runners `test_sgsl_parity.py`, `test_sgsl_assembler.py` (script invocation + exit code, **not** pytest — see §I.1)

**Pipeline governance**

`../90-status/LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md` — the recorded ADR-skip failure in this same sub-arc; the reason §J's ADR is REQUIRED rather than conditional.

**Technology direction**

`../30-reference/LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` (current; **unpinned** — see §I.2) · `../30-reference/LANE-2-ADK-RUNTIME-SELECTION.md` (superseded on direction; retains the shared E3-R1..R8 criteria and the §9 failure criterion) · `../30-reference/LANE-3-DIRECTION-PROVISIONAL.md` (**mandatory to apply**, non-authoritative as a document — §I.2) · `../30-reference/lane-2-refs.md` (research reference list) · `AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md` (architectural basis, this folder)

**Downstream drafts (not authority)**

`../90-status/LANE-2-CONTROL-PLANE-EVIDENCE.md` — three verified findings supporting §J item 2(c)–(f). Evidence only; decides nothing.
