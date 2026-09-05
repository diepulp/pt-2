---
id: PRD-096
title: Lane 2 Coordination Plane — Loyalty / RS→Loyalty `e3` Exemplar
owner: Vladimir Ivanov
status: COMPLETE 2026-09-05 (EXEC-097 Phases 0–12; WS_EFFICACY signed GRANTED) — `prd-approved` gate passed 2026-09-02 by the human scope authority, after one DA review and three independent audits (all zero-P0). Freeze-ready; handoff is `/build PRD-096`.
created: 2026-09-02
scope_authority: FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md (ratified 2026-09-02)
design_authority: agentic-harness-authority
intake_ref: docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md
structured_ref: null   # No FIB-S JSON exists. Recorded deviation (checkpoint `fib_context.deviation`): scope authority is a ratified constitutional-class FIB in the SGSL/LANE-2 arc, not a docs/60-release FIB-H/FIB-S pair. Anchors extracted manually by CONTENT, not by section letter (§P is "Governing Principle", not exemplar scope). Treated as fib-bound to RETAIN containment. Identical precedent: PRD-094, PRD-095. Ratified by the user 2026-09-02 at the srm-ownership gate.
proof_oracle: docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md (FROZEN 2026-09-02)
sec_note: docs/30-security/SEC-NOTE-LANE-2-CONTROL-PLANE.md (security_posture: conditionally_sound)
adr_refs: [ADR-067, ADR-066, ADR-065, ADR-064]   # ADR-067 is this PRD's primary constraint; ADR-064/065/066 referenced, not re-decided.
renders_derived_value_surface: false
---

# PRD-096: Lane 2 Coordination Plane — Loyalty / RS→Loyalty `e3` Exemplar

> **One conformity test governs every workstream below:** for every proposed Lane 2 behavior, identify whether it **exposes, composes, orders, or bounds** governance facts. If it **chooses, ratifies, reinterprets, invents, promotes, or mutates** one, it has crossed **ADR-067-A §1.1**. Where deterministic eligibility cannot decide, the only lawful routes are an authorized specialist judgment capability or a human judgment gate — never a model inside the coordinator, and **not conditionally** on whether a deterministic alternative happens to exist.

> **Citation rule (binding).** Downstream artifacts cite **ADR-067-A / -B / -C / -D**, never a **bare** section number that may move. Identifier-plus-section (`ADR-067-B §2.4`) is the correct form and is what the ADR itself uses.

## 1. Summary

Build one durable, typed coordination plane for exactly one governed remediation case — Loyalty / RS→Loyalty `e3` — that consumes Lane 1 through `semantic_mediation()` alone, progresses by deterministic eligibility, suspends for human authority, converges on a predicate over case state and obligations, hands bounded intent to the existing build pipeline through a replaceable adapter, and reopens only the affected reasoning path when post-build proof fails.

This is the **first arc in the family to persist state**. Both predecessors were zero-persistence. That single change is why a SEC note was required here and why ADR-067 exists: a durable store of governance-derived conclusions can go stale, be written by the wrong actor, be replayed, or — the dominant risk — quietly begin to be consulted *as authority*. Every field in §Appendix C therefore carries exactly one of ADR-067-A §1.3's four frozen write-authority classes, and the checkpoint is a **cache with a stated basis**, never an authority.

The exemplar's success is judged **against the frozen proof oracle read directly**, not against this build's own test suite — the standard all three prior arcs were held to.

## 2. Governing decisions (referenced, not re-decided)

1. **ADR-067** *(primary constraint)* — Lane 2 Coordination Boundary, Accepted 2026-09-02.
   - **ADR-067-A** Coordination Authority — ADR-066 extends to the coordination layer; the no-selected-route rule is **structural**; four classes of write authority; §L Q2 answered (all SGSL-sourced meaning stays semantically owned by Lane 1); §L Q3 **ratified** at class level by the human scope authority, with each human-only field claim ratified individually when this PRD names fields.
   - **ADR-067-B** Runtime and Reopening — runtime is mechanics beneath PT-2-owned semantics; only the **embedded in-process OSS library** is admissible; the **documentation-authority rule**; an **exact version is pinned** as the evidentiary baseline; reopening is semantic invalidation and must be **non-destructive**; §2.8 re-evaluation trigger.
   - **ADR-067-C** Execution Boundary — convergence is a predicate over case state and obligations; the handoff is bounded, typed, and reached through a **thin replaceable adapter**; `ExecutionResult` feeds **post-build proof, not** the pre-execution convergence predicate; Lane 3's gate stays shut.
   - **ADR-067-D** Durable Semantic Identity — Lane 2 may not manufacture snapshot identity locally; §L Q11 **ruled**: a resumed case MUST re-run `semantic_mediation(...)` before governance-dependent progression, compare against the persisted projection, and invalidate affected downstream state. **No new Lane 1 field for v0.**
2. **ADR-066** — the CHECKING/SELECTING judgment boundary. Extended to the coordination layer by ADR-067-A §1.1; not amended here.
3. **ADR-065** — the observed-vs-ratified authority firewall. `observation_status` and `authority_status` stay independent; `observed_competing_sites` stays unranked; no `authoritative_site` is inferred. Ratifying one is reserved to a **different FIB's gate** and is out of scope.
4. **ADR-064** — the ruling contract at **v0.1.0** (31 required fields). Any `CaseState` projecting ruling fields targets v0.1.0, never archived v0.0.
5. **`LANE-2-E3-PROOF-ORACLE.md`** — FROZEN 2026-09-02, 12 predicates / 14 checks. Frozen **before** this PRD precisely so the PRD cannot design its own success test. Amendment rule 3 permits **widening only**; narrowing it to match what the build achieves is forbidden. PF-1 is the worked example.
6. **`SEC-NOTE-LANE-2-CONTROL-PLANE.md`** — `conditionally_sound`. Controls C2/C3 (→ ADR-067-A), C5 (→ ADR-067-A §1.2), C7 (→ ADR-067-C) are now unblocked; C4's **mechanism is selected** by ADR-067-D's ruling (realizing it is AC-8, not a discharge); **C1 and C8 remain EXEC obligations** under bars this PRD restates but does not relax.

## 3. User flows — the containment loop, §E steps E1–E10

**Happy path (governed, with a human gate — the shape `e3` actually takes).**

| Step | Behavior |
|---|---|
| **E1** | A Loyalty `e3` remediation case is opened → one typed durable case state with stable `case_id`. `assert_exemplar_scope()` refuses any seam but `e3` at runtime; widening means opening a gate, never editing the guard. |
| **E2** | The case calls Lane 1 through **the single semantic intake/revalidation boundary** (§C.5) → the returned envelope is stored **verbatim** as `sgsl_projection`, with `sgsl_basis` recording the basis it claims. Nothing is re-shaped, normalized, or re-derived. |
| **E3** | Deterministic eligibility predicates run over current case state → each capability is `eligible` or **explicitly** `blocked{unsatisfied_predicate}`. No model participates. |
| **E4** | Eligible evidence-acquisition capabilities are activated → each may write **only** the fields it is authorized to produce (Appendix C, class *capability-produced*). |
| **E5** | Parallel findings rejoin under an explicit merge rule → union keyed by `(capability_id, finding_id)`, **no deduplication across capabilities**. Contradictions, missing evidence, and competing sites survive as explicit entries; nothing is flattened into synthesis. |
| **E6** | `e3` projects `human_decision_required: true` and `permitted_sdlc_routes: [ADR, investigation]` — two members, so no deterministic singleton exists. The case **suspends** with the pending gate, the relevant evidence, and the required authority preserved durably, bound to `case_id` **and** to the runtime checkpoint id it was granted against. |
| **E7** | Human input arrives → **before any governance-dependent progression**, the case re-runs `semantic_mediation(...)` through the §C.5 boundary, compares the result against `sgsl_projection`, and invalidates affected downstream state on divergence (ADR-067-D §4.5). **On divergence, any gate decision bound to the superseded basis stops authorizing** (§C.3) — it remains readable as evidence, but a new gate act is required if judgment is still needed. Only then is deterministic eligibility recalculated. |
| **E8** | The convergence predicate evaluates over case state and obligations. On success it emits `ExecutionIntent` through a thin adapter to the existing deterministic build pipeline. On failure it names **which obligation is unsatisfied**. |
| **E9** | Post-build proof re-evaluates the governed case, consuming `ExecutionResult`. Any SGSL re-evaluation it needs goes through **the same single boundary** (§C.5) — ADR-067-C §3.4's diagram names this step *"POST-BUILD PROOF / SGSL RE-EVALUATION"*. A conformant case may close. A failed proof identifies which prior claim, evidence dependency, or remediation assumption is invalidated. |
| **E10** | Only dependent case state is marked stale → deterministic eligibility reactivates the affected reasoning path while unaffected lawful findings retain their **original** derivation. The superseded lawful path stays **readable as evidence**. |

**Unhappy path A — out-of-scope seam.** Any `seam_id` other than `e3` is refused by `assert_exemplar_scope()`; no case is created.

**Unhappy path B — execution succeeded, obligation unsatisfied.** A case presented with a **successful** `ExecutionResult` and an unsatisfied governance obligation **does not close**. This is run as a negative case, not asserted (oracle P11b; §Q is explicit that a design-document statement does not discharge it).

**Unhappy path C — basis moved during suspension.** The graph legitimately evolves between suspend and resume. E7's comparison detects divergence and routes it into the **existing** semantic-invalidation path (ADR-067-B §2.5) — no parallel staleness mechanism is created, and §2.6's non-destructiveness governs the result.

## 4. Acceptance criteria (verifiable)

Every AC names its §E step, its oracle predicate, and a proof that reads something **outside** this build. A predicate discharged solely by a Lane 2 test passing is inadmissible (oracle admissibility rule 2).

**Coverage is stated so it can be checked, not asserted.** Across the table below: all **14** oracle checks appear (12 predicates, P11a split into P11a-i/P11a-ii), all **10** §E containment-loop steps appear, and all **8** SEC controls (**C1–C8**) and **8** threats (**T1–T8**) appear as parenthetical tags. Anyone re-verifying this should grep the table rather than trust this sentence.

| AC | Obligation | §E | Oracle | Proof |
|---|---|---|---|---|
| **AC-1** | One durable typed case state; every capability read from and wrote to one `case_id`. | E1 | **P1** | Read the persisted case directly; every fact a capability acted on is present in it. No input reconstructed from a transcript or prose handoff. |
| **AC-2** | **One SGSL access boundary.** Exactly one Lane 2 module calls `semantic_mediation`; initial intake, resume revalidation, and post-build re-evaluation all route through it. `query_governance`, `evaluate_seam`, `get_evidence`, and any graph read appear **nowhere** in Lane 2. | E2, E7, E9 | **P4** (SEC C6/T6) | Enumerate Lane 2's call sites + an import allowlist over the coordination package: `semantic_mediation` has **exactly one** call site. A single direct SGSL-primitive call falsifies — and so does a *second* `semantic_mediation` caller, which is how WS7 or WS9 would drift into being a second SGSL consumer. |
| **AC-3** | SGSL values are read-only projections, preserved verbatim **relative to the basis the case actually reasoned from**; divergence from the current basis is **detected and handled** per ADR-067-D. | E2, E7 | **P5** | **Two distinct checks — see §C.6.** *(i) Fidelity:* **capture the `SemanticMediationResult` returned at the single §C.5 boundary and prove the persisted `sgsl_projection` is its verbatim representation**; structural immutability (§C.2 limb 2) holds it so thereafter. The comparison is *return value vs. persisted value*, which are two different things — checking the persisted projection against itself would make "the stored value equals itself" the evidence. Fidelity is **not** checked by diffing against a *fresh* call, since byte-equality with a fresh call would score ordinary governance evolution as corruption. *(ii) Divergence:* at resume, a fresh `semantic_mediation` result is compared against the persisted projection, and any divergence is detected and handled. |
| **AC-4** | Deterministic eligibility; blocked capabilities remain **explicitly** blocked with the unsatisfied predicate named. No model client is reachable from the coordinator. | E3 | — (ADR-067-A §1.1) | Import/dependency allowlist over the coordination package contains no model client; every `blocked` verdict carries `unsatisfied_predicate`. |
| **AC-5** | Each capability wrote **only** fields it is authorized to produce (Appendix C). | E4 | **P1** (SEC C3/T3) | **Read the persisted case directly**; every field's recorded writer matches its assigned class (Appendix C). The write-path rejection of an unauthorized write is **supporting evidence, not the discharge** — a Lane 2 test alone is inadmissible under oracle rule 2. |
| **AC-6** | At least one real fan-out/join over **independently produced** contributions; contradictions survive the join. | E5 | **P3** | The joined state still shows the contradiction, the missing evidence, or the competing sites as **explicit** entries. A narrative synthesis or a silently dropped branch falsifies. |
| **AC-7** | Human gate suspension is durable and **bound to `case_id` and to the checkpoint id it was granted against**; a decision whose bound basis has since moved **cannot authorize**, structurally. | E6, E7 | **P12** (SEC C2/T2) | A recorded gate outcome can be distinguished from "a decision exists in this file". **Run the stale-decision case:** grant a gate, move the basis, resume — and observe that `HumanGateGranted` cannot be constructed from the superseded decision while that decision is still readable as evidence. A decision granted against a basis that has since moved is a **replay** even though nobody replayed it. |
| **AC-8** | **Resume precondition.** A resumed case re-runs `semantic_mediation(...)` **before** governance-dependent progression, compares against the persisted projection, and invalidates affected downstream state. | E7 | **P5, P8, P12** (SEC C4/T4) | Kill the process, resume, and ask the case its semantic basis and whether it is current. A resume that advances on a stale basis violates the rule **even if it later re-derives the same values**. |
| **AC-9** | Persisted values are **not authoritative past a freshness point**. | E7 | **P8** (SEC C1/T1) | Trace each governance-dependent decision to its source; any decision taken at or after a freshness/revalidation point consulted a re-derived basis, not the carried-forward one. Reading persisted state after restart is the point of durability and is *not* the violation; using the checkpoint as **new semantic authority** is. |
| **AC-10** | Convergence is a predicate over case state and obligations; failure names **which** obligation is unsatisfied. Its signature is **structurally incapable** of accepting `ExecutionResult`. | E8 | **P9** (ADR-067-C §3.1/§3.4) | Read the convergence function's **type signature**. `ExecutionResult` is not a parameter — convergence has already fired before execution exists. |
| **AC-11** | Bounded typed handoff through a **thin replaceable adapter**; coordination references no build-mechanism internals. | E8 | **P9** | Substituting the adapter requires **no change to coordination logic**. Replaceability is the test. |
| **AC-12** | **Execution success is not resolution.** A case with a successful `ExecutionResult` and an unsatisfied governance obligation **remains open**. | E9 | **P11b** *(non-discretionary)* (SEC C7/T7) | **Run the negative case** and observe the case remain open. Not dischargeable by assertion. |
| **AC-13** | Selective, **non-destructive** reopening: only the affected branch reopens; unaffected lawful findings retain their **original** derivation, not a recomputed identical one. | E10 | **P2, P10** | After reopening, the superseded lawful path is **still readable as evidence**. A full case re-run, a rollback, an overwrite, or a discard falsifies. **This property is authoritative regardless of what any library actually does.** |
| **AC-14** | **Structural absence of route selection.** `CaseState` has no Lane-2-owned field capable of holding a Lane-2-selected governance route — not nullable, not validated-empty. **The projected SGSL subtree is immutable**, so Lane 1's `HISTORICAL/SOURCE ONLY` route fields cannot be written into (§C.2). | — | **P6** (SEC C5) | Read the `CaseState` **type**, not its runtime values. Enforcement point: the `RouteAuthorization` union (§C.3) has **exactly one constructible variant for `e3` — `HumanGateGranted` — and no coordinator-selectable alternative exists**; plus a tested rejection of any write targeting `sgsl_projection`. |
| **AC-15** | Observation stayed independent of authority. | — | **P7** (SEC C5/T5) | Competing-site order equals source order; `observation_status` and `authority_status` exist separately; `authoritative_site` is whatever Lane 1 supplied, unmodified. Reordering, scoring, tie-breaking, a merged "is it settled?" value, or an inferred site falsifies. |
| **AC-16** | **Coordination value.** The case required at least one coordination behavior the static ruling cannot express. | — | **P11a-i** *(non-discretionary)* | Read `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml` **directly** and name the behavior it does not and cannot express — selective reopening, independent fan-out/join, or durable human suspension. |
| **AC-17** | **Smallness.** No generic routing or policy machinery beyond what the `e3` path actually exercised. | — | **P11a-ii** *(non-discretionary)* | Enumerate the coordination surface and match **each construct** to an `e3` execution that used it. Unexercised generality is the finding. A policy DSL, a general rule engine, a capability registry, or unexercised routing constructs falsify. **Includes `RouteAuthorization`'s constructor set** — see §C.3. |
| **AC-18** | **Runtime pin + falsifiability.** An exact runtime version is pinned and recorded as the evidentiary baseline; the evidence packet's version-relative claims are re-verified against it. | — | ADR-067-B §2.4 | The pin is recorded in the EXEC-SPEC. Until re-verification, packet claims are **direction, not warrant** — including the branch-preserving checkpoint mechanism P10's note relies on (oracle PF-1). |
| **AC-19** | **E3-R6 determination is recorded and acted on.** Whether non-destructive reopening required runtime fork, or was achieved by appending invalidation marks to a single lineage, is stated explicitly. | E10 | ADR-067-B §2.7/§2.8 | If E3-R6 proves **not load-bearing**, the runtime selection is re-evaluated against the remaining **E3-R1..R8**. The selection **may survive**; it **may not silently persist without the re-examination**. **Sequencing — recorded interpretation, not a restatement:** §2.8 requires the re-evaluation *"before EXEC"* while §2.7 makes the triggering determination *"an EXEC-level determination"* — the frozen text is circular as written. This PRD reads it as: the determination is made at EXEC design time, and a negative result **halts EXEC implementation** until the comparative re-examination completes. Recorded explicitly so a later reader does not mistake it for a narrowing of frozen text; if the scope authority intends otherwise, that is a ruling to make, not an inference to draw. **This disposition must also be recorded upstream** — in the ADR-067 amendment log or the arc completion record — so the PRD is not the only place explaining a reading of frozen authority. |
| **AC-20** | **Placement bars hold.** The coordination module lives **outside `sgsl/`**, and the checkpoint store is **not** in the PT-2 Supabase application database. | — | SEC C1/C8, T8 | `test_f_sgsl_package_performs_no_filesystem_io` still passes package-wide; no SRM entry, migration, or RLS policy is introduced by this feature. |
| **AC-21** | **Runner rule.** Every gate citing a test result specifies the canonical script runner and its **exit code**. | — | Oracle rule 1 | Gates read `python3 test_*.py` → **exit 0**. A pytest pass count is **not** admissible evidence: SGSL test modules `return` a failure list instead of asserting, and report **19/19 green under pytest** while the script runner exits 1 at **RED 10/11**. |

## 5. Out of scope

Inherited from ADR-067 Non-Goals and FIB §G/§K; none is a re-litigable PRD choice.

- No coordinator write authority over `authoritative_site`; no inference, ranking, ordering, scoring, or tie-breaking of competing authority sites. Ratifying one belongs to **`FIB-org-graph-governance-retrofit` §13** — open and unconsumed, and **not this feature's gate**.
- No collapse of `observation_status` and `authority_status` anywhere in case state.
- No LLM-selected governance routing, **unconditionally**.
- No adoption of the runtime's Platform or Server product, its client SDK, remote-client construction, hosted control plane, or mandatory tracing SaaS. A claim about runtime behavior sourced from that surface is **inadmissible even when factually true of it** (ADR-067-B §2.3).
- No generalized replay engine, workflow scheduler, multi-case scheduler, native graph engine, or replay/observability UI.
- No selection of a Lane 3 runtime, no scheduling of Lane 3 work, no coupling to build-mechanism internals. **Lane 3's gate stays shut** — ratification opened the Lane 2 subsection only.
- No local minting of digests or snapshot identity inside Lane 2; no amendment of the Lane 1 envelope contract by any Lane 2 artifact.
- No second remediation case, no reusable coordination framework, no distributed agent execution, no cross-case scheduling, no A2A, no new MCP topology.
- No replacement, amendment, or expansion of SGSL semantics; no reopening of the constitutional/organism graph model.
- No generalization of the mutation-authority matrix beyond the `e3` case.

## 6. Data classification

**Governance-integrity / operational — no PII, no financial values, no credentials, no casino-scoped tenant data.** This feature touches **zero** application tables, so there is no CRUD surface and no RLS policy; casino-scoped tenancy (ADR-015/020/024/030) does not apply. Recorded as a **decision, not an omission**.

The material change from both predecessors is durability. The checkpoint stores governance projections, human-gate decisions and their authority context, and evidence **references** (`{path, anchor}` citations, never inlined copies — copying evidence bodies would create a second evidence model). The risk is **integrity and staleness, not confidentiality**; encryption would address neither. Semantic-basis identity is version strings only — **known insufficient**, which is threat T4, controlled for v0 by ADR-067-D's mandatory re-evaluation rather than by an envelope change.

## 7. Feature Classification and Transport Selection

Re-derived here, not cited from PRD-094/PRD-095, per PRD-094's recorded non-precedent note.

| Field | Value |
|---|---|
| `primary_classification` (ADM-1) | **support_tooling** (decision-tree step-8 branch_no) |
| `secondary_classifications` (ADM-2) | **None** |
| `qualifier` (ADM-3) | **null** |
| `authors_domain_fact` (ADM-4) | **false** — authors coordination state over governance artifacts, not a domain fact |
| `emits_projection_input` (ADM-5) | **false** |
| `requires_transactional_outbox` (ADM-6) | **false** |
| `consumes_outbox_events` (ADM-7) | **false** |
| `renders_financial_surface_values` (ADM-8) | **false** |
| `selected_transport` | **none_no_domain_transport** |
| `narrowest_valid_transport_justification` | Zero SRM tables, zero runtime services, zero events, zero operator surfaces in the PT-2 application. **Embedded in-process coordination module** plus a non-application durable checkpoint store. *(Deliberately not "Python module": the runtime language/package integration boundary is §L Q9, which §9 assigns to EXEC. SGSL is Python today and Python may well be the outcome, but this PRD does not settle a question it says belongs to EXEC.)* Decision tree dead-ends at step 8 (branch_no) — same outcome class as PRD-094 and PRD-095. |
| `rejected_mechanisms` | REST/RPC, outbox (no projection input), Supabase table (barred by SEC C1 at Phase 0), web UI (§G exclusion), MCP topology (§K trigger) — each named and explicitly deferred. |
| `new surface/actor/integration/workflow` (ADM-9) | **true** — a human-gate operator surface (CLI only, §Appendix A item 2) and a durable checkpoint store are both new. |
| `fib_amendment_required` / reference (ADM-10) | **No.** The ratified FIB §E containment loop already represents the human-gate behavior and the durable case; ADR-067 constrains but does not amend it. **`scope_expansion_check`:** no application-domain trigger fires; `new_authority_claim` does **not** fire — Lane 2 is structurally barred from selecting governance routes or ratifying authority sites. Durable persistence **is** new relative to both predecessor arcs and is contained by the Phase 0 bar against the PT-2 application database. |

**Non-precedent note (carried forward):** this re-derivation does not itself make `support_tooling` an accepted `primary_classification` enum value.

**Semantic posture.** New vocabulary (`CaseState`, `RouteAuthorization`, `ExecutionIntent`, `ExecutionResult`, `InvalidationMark`) is **harness-internal** — never a DTO, migration, API, or UI term — so SRL §9 is not formally triggered, same as both predecessors. It is still vocabulary admission and is named here explicitly rather than treated as a no-op.

## 8. Definition of Done

> **COMPLETE 2026-09-05** — all items below discharged by EXEC-097 Phases 0–12. Terminal evidence: `docs/00-vision/agentic-loop/SGSL/LANE-2/90-status/LANE-2-E3-EFFICACY-REVIEW.md` (WS_EFFICACY, signed GRANTED 2026-09-05; F-1 R10-1 reading accepted; F-2 `Assignment.field` ruled for deletion in a follow-up commit). Arc STOPS behind SGSL FIB §13.

- [x] AC-1…AC-21 all verifiable, with each proof reading an artifact **outside** this build.
- [x] **Gate L2-H1 (human, blocking):** the four human-only **leaves** **HG-1…HG-4** (Appendix C §C.4) are **individually ratified** against ADR-067-A §1.3's frozen taxonomy. The ratification ask is the four leaves, **not** the `human_gate_decisions[]` aggregate — that record is mixed-authority and its two capability-produced leaves (**GC-1**, **GC-2**) are outside the ask. Per ADR-067-A §1.5 each claim is ratified individually; an implementation agent may prepare them, only a human may pass the gate. Sequenced **before** EXEC implementation, mirroring the Gate H9 precedent.
- [x] **AC-14 enforcement point is named in code**, not in prose: `RouteAuthorization` has **exactly one constructible variant for `e3`, `HumanGateGranted`**, with no coordinator-selectable alternative, checked by reading the type — **and** the projected SGSL subtree is structurally immutable, with writes into it rejected and that rejection tested (§C.2 limb 2).
- [x] **AC-10 enforcement point is named in code**: the convergence signature cannot accept `ExecutionResult`.
- [x] **AC-12 is run**, not asserted — the negative case executes and the case remains open.
- [x] **AC-2's one-call-site invariant holds:** `semantic_mediation` has exactly one call site across Lane 2, used by intake, resume and post-build alike (§C.5). A second caller is a finding, not a convenience.
- [x] **AC-7's stale-decision case is run:** grant a gate, move the basis, resume — `HumanGateGranted` is not constructible from the superseded decision, and that decision is still readable as evidence (§C.3).
- [x] **No acceptance criterion leans on `sgsl_basis` as identity.** It is two nullable version strings with no digest behind them (§C.6); the envelope carries no timestamp at all.
- [x] **AC-19 determination recorded.** If E3-R6 is not load-bearing, the comparative re-evaluation against E3-R1..R8 has occurred **before** EXEC implementation proceeds.
- [x] **AC-18 pin recorded** and the evidence packet's claims re-verified against it, or explicitly still carried as direction.
- [x] Placement bars verified (AC-20): module outside `sgsl/`, checkpoint store outside the PT-2 application database.
- [x] All test gates cite `python3 test_*.py` and **exit code**, never a pytest pass count (AC-21).
- [x] **Proof run against the frozen oracle**, read directly. P11a-i, P11a-ii and P11b are **non-discretionary** — failing any one falsifies the exemplar. A partial pass on the remaining eleven checks is an **accepted-with-findings** outcome for a **human** to rule on, not an automatic reject.
- [x] The oracle was **not narrowed** to match what the build achieved (amendment rule 3 permits widening only).
- [x] Human efficacy review accepts the exemplar against the oracle.
- [x] **DA review passed 2026-09-02 — no P0.** Two P1 findings raised and remediated in-document: **P1-A** `RouteAuthorization.DeterministicSingleton` was unexercised generality that would have failed the non-discretionary oracle predicate **P11a-ii** (no `e3` path can reach it — `e3` projects two permitted routes), collapsed to a single constructor; **P1-B** AC-5's proof was a Lane 2 test, inadmissible under oracle rule 2, restated as the external check oracle **P1** actually specifies. Two P2 (the §2.8 sequencing circularity now named rather than silently resolved; C4 wording) and two P3 (citation-rule wording, AC-16 path) also applied.
- [x] **Second independent audit passed 2026-09-02 — no P0.** Six further findings, all substantiated against the artifacts before patching and all applied: **(1)** *"called once"* replaced by the one-call-site invariant (§C.5) — the old wording contradicted ADR-067-D §4.5's resume requirement and would have pushed WS7/WS9 into becoming a second SGSL consumer; **(2)** a stale human-gate decision now **structurally cannot authorize** while remaining readable as evidence (§C.3) — without this, SEC **C2** was defeated by the replay path the SEC note names; **(3)** three Appendix C misclassifications corrected — `revalidation_log[]` is Lane 2 metadata not SGSL content, `contradiction_marks[]` is derived not capability-produced, and **`mediated_at` was removed after direct inspection proved the envelope carries no timestamp field at all**; **(4)** AC-3's comparison semantics repaired — an envelope cannot be diffed against two version strings (§C.6); **(5)** §7 no longer pre-decides Python, which §9 assigns to EXEC as §L Q9; **(6)** `granted_by` downgraded from non-repudiation to attribution with a deferred risk and trigger (§C.7). Minor: `opened_at` promoted to a real field; the "12 predicates / 14 checks" count and the 14/14 AC coverage verified mechanically rather than by hand.
- [x] **Third independent audit passed 2026-09-02 — no P0, no architectural drift.** Three P1 consistency defects plus one P2, all substantiated against ADR-067-A §1.3's frozen taxonomy before patching, all applied: **(1)** AC-14 and the DoD still demanded *"exactly two constructors"* after §C.3 had collapsed `RouteAuthorization` to one — a direct self-contradiction that would have made EXEC impossible to satisfy consistently; **(2)** `sgsl_basis` was classified SGSL-projected, but that class requires the Lane 1 value be carried *verbatim, never re-shaped*, and a two-field extraction into a new object is a re-shape — reclassified **deterministically derived**, which also means it cannot drift from the projection it summarizes; **(3)** `opened_at` was classified deterministically derived, but a clock reading is an external input, not a pure function over fields — reclassified **capability-produced** with the case-opening capability as sole producer; **(P2)** AC-3's fidelity check compared the persisted projection *against itself*, which is not evidence — now compares the value returned at the §C.5 boundary against the persisted one, with §C.2's immutability holding it thereafter. **Found while verifying, not raised by the audit:** `granted_at` and `bound_checkpoint_id` carried the identical taxonomy defect as `opened_at` and were reclassified with it — fixing one and not the other would have left the taxonomy incoherent at precisely the place Gate L2-H1 ratifies against.
- [x] **Fourth independent audit passed 2026-09-02 — no P0, no architectural drift.** Two P1 plus one P3, all substantiated before patching, all applied. **(1)** The v0.5 reclassification exposed a consequence one level up: `human_gate_decisions[]` was still classed **human-only** as an aggregate while two of its six leaves are capability-produced — which cannot satisfy ADR-067-A §1.3's *exactly one class per field*, and matters because **Gate L2-H1 ratifies this exact boundary** and cannot ratify "human-only" for a record a capability partly writes. Fixed by classifying **leaves, not containers**, with the gate-recording capability defined as the **atomic assembler, not the author** of the human values — the same principle the taxonomy already runs on: *authority follows information provenance, not who executes the write*. Verified that `human_gate_decisions[]` is the **only** mixed-authority aggregate, so the rule bites in exactly one place rather than opening a loophole. **(2)** §C.3's *"bound semantic basis is still current"* had no definition — the record stores `case_id` and `bound_checkpoint_id`, not a basis reference, so EXEC would have had to invent the meaning. Defined explicitly: the basis **is** the immutable `sgsl_projection` inside the checkpoint that `bound_checkpoint_id` identifies; no Lane-2-minted identity is introduced, keeping it congruent with ADR-067-D §4.4. **(P3)** Appendix E ordered v0.5 before v0.4.

## 9. Handoff

On `prd-approved`: **`/build PRD-096`**. The EXEC-SPEC realizes Appendix B's workstreams, Gate L2-H1, and the oracle proof run, and resolves the two questions the FIB defers to EXEC — **§L Q4** (exact persistence placement and lifecycle, constrained by SEC C1) and **§L Q9** (runtime language/package integration boundary, constrained by SEC C8). Feature-pipeline stops here, per this arc's convention (matches PRD-094 §9 and PRD-095 §9).

---

## Appendix A: Deferred `§L` questions closed by this PRD

The five **GATING** questions (Q2, Q3, Q5, Q7, Q11) are closed by ADR-067 and are **not reopened here**. Q4 and Q9 are EXEC. This PRD closes the five deferrables assigned to it.

1. **Q1 — exact `CaseState` field schema.** Closed by **Appendix C**. Each field carries exactly one of ADR-067-A §1.3's four frozen classes; the human-only claims go to Gate L2-H1 for individual ratification.

2. **Q6 — exact human-gate operator interaction surface.** **Closed: a CLI pair, no UI.** `list-pending-gates` (reads the suspended case, its pending gate, preserved evidence, and required authority) and `grant-gate` / `deny-gate` (writes the human-only fields, bound to `case_id` and the checkpoint id). *Rationale:* §G excludes a generalized replay/observability UI and §K makes "new operator-visible surfaces unrelated to supervising the case" an expansion trigger. A CLI is the narrowest surface that supervises the case, and it is the same surface class the arc's predecessors already use.

3. **Q8 — relationship between post-build SGSL re-evaluation and branch invalidation.** **Closed:** post-build proof emits a typed result naming the invalidated **claim**, **evidence dependency**, or **remediation assumption**. A **pure function** maps that naming onto `invalidation_marks` over dependent case state; deterministic eligibility then recomputes and reactivates **only** the affected path. The E7 resume-basis comparison feeds this **same** path — no parallel staleness mechanism exists (ADR-067-D §4.5, consequence 2). Non-destructiveness (ADR-067-B §2.6) governs both entries.

4. **Q10 — is the ratified `SemanticMediationResult` sufficient for a durable `e3` case?** **Closed BY INSPECTION. The question's premise is falsified.** All six allegedly "omitted" mechanical facts are **REQUIRED and populated** fields in the ratified schema: `obligation_status`, `temporal_posture`, `failure_visibility`, `recovery_owner` in `$defs.governance_state` (`service.py:344-348`, read off `build_ruling`); `known_fractures` and `observed_sibling_hazards` in `$defs.boundary_limitations` (`service.py:372-374`). `assembler.py:304` and `:312` pass both blocks through verbatim. **Verdict: sufficient in content for v0; no Lane 1 re-ratification is raised for these six facts.** The one genuine insufficiency is **tamper-evidence** — the envelope carries `graph_version` and `ruling_schema_version` as version **strings only**, no digest of any kind, while the steward ruling it derives from carries five. That is threat T4, and it is closed **for v0** by ADR-067-D's mandatory re-evaluation on resume rather than by an envelope change. *(Source: checkpoint verification finding V-2, which CORRECTED a skill claim that these six were a genuine coverage gap. Raising a Lane 1 re-ratification for them would have cost a wasted PRD cycle and a spurious §I.2 routing.)*

5. **Q12 — exact `ExecutionIntent` / `ExecutionResult` field shapes.** Closed by **Appendix C §C.3**, bounded to what the current build path actually needs.

**Recorded dangling references in the source text (editorial, not blocking).** `D-R8` is cited by FIB §Q but defined nowhere in the arc — a grep of `docs/00-vision/agentic-loop/SGSL/` returns exactly one hit, the citing sentence itself. Its substance is independently anchored by FIB §J item 2(f) verbatim. Separately, **§L Q10 cites "§N Q16"** but §N contains **fourteen** questions; the pairing is presumably §N Q13 (runtime-insufficiency evidence) or a removed item. Both are recorded rather than guessed at; correcting them is a FIB editorial matter.

## Appendix B: Implementation plan (informative — realized formally in the EXEC-SPEC)

Each workstream states the ADR-067-A §1.1 verb it satisfies (**expose / compose / order / bound**). A workstream whose behavior cannot be explained entirely by those four verbs has crossed the boundary and is rejected at DA/EXEC review.

| WS | Work | Verb | Closes |
|---|---|---|---|
| **WS1** | Lane 2 contract module: `CaseState`, `RouteAuthorization`, `ExecutionIntent`/`ExecutionResult`, `InvalidationMark`. **Placed outside `sgsl/`**; **projected SGSL subtree structurally immutable** (§C.2 limb 2). | bound | AC-14, AC-20, Q1, Q12 |
| **WS2** | The **single semantic intake/revalidation boundary** (§C.5) — sole `semantic_mediation` call site, sole writer of SGSL-projected fields, sole producer of `revalidation_log[]`. | expose | AC-2, AC-3 |
| **WS3** | Per-field write-authority enforcement at the write path, **including tested rejection of writes targeting `sgsl_projection`**. | bound | AC-5, AC-14 |
| **WS4** | Deterministic eligibility predicates; explicit blocking with named unsatisfied predicate. | order | AC-4 |
| **WS5** | Fan-out and contradiction-preserving join (union keyed by `(capability_id, finding_id)`). | compose | AC-6 |
| **WS6** | Human-gate suspend/resume, CLI surface, gate binding to `case_id` + checkpoint id. | bound | AC-7, Q6 |
| **WS7** | Resume precondition: re-run `semantic_mediation`, compare, invalidate. | compose | AC-8, AC-9 |
| **WS8** | Convergence predicate + the replaceable build adapter. | order | AC-10, AC-11 |
| **WS9** | Post-build proof consumption and invalidation mapping. | compose | AC-12, Q8 |
| **WS10** | Selective non-destructive reopening; E3-R6 determination recorded. | order | AC-13, AC-19 |
| **WS11** | Runtime pin + evidence re-verification. | bound | AC-18 |
| **Gate L2-H1** | **Human ratification of HG-1…HG-4.** Not an implementation workstream. | — | Q3 field-level |
| **WS12** | Oracle proof run against the frozen predicates, read directly. | — | DoD |

## Appendix C: `CaseState` field schema and mutation-authority assignment (closes §L Q1)

Every field belongs to **exactly one** of ADR-067-A §1.3's four frozen classes. The taxonomy is frozen; only the per-field assignment is authored here, and the human-only claims are ratified individually at Gate L2-H1.

### C.1 — Field table

| Field | Class | Writer / rule |
|---|---|---|
| `case_id` | deterministically derived | Pure function of `(seam_id, opened_at)`; write-once. |
| `seam_id` | deterministically derived | Fixed to `"e3"` by `assert_exemplar_scope()`. |
| `opened_at` | **capability-produced** | Sole producer: the **case-opening capability**. Write-once; the second input to `case_id`. **Not deterministically derived** — that class means *computed by a pure function over other fields*, and a clock reading is an external input, not a function over state. Named explicitly because `case_id`'s derivation rule is meaningless if the instant it consumes is not itself a field. |
| `sgsl_projection` | **SGSL-projected** | Intake **or revalidation** step only. Stored **verbatim**; read-only to every other Lane 2 actor; never re-shaped, normalized, or re-derived. |
| `sgsl_basis` | deterministically derived | **Pure extraction from the immutable `sgsl_projection`:** `{graph_version, ruling_schema_version}` read off `SemanticMediationResult.derivation_provenance` (`sgsl/contract.py:146-147`), **both nullable there**. Nothing else. **Not SGSL-projected** — that class requires the Lane 1 value be carried *verbatim, never re-shaped*, and a two-field extraction into a new object is a re-shape. Being derived also means it cannot drift from the projection it summarizes. See §C.6. |
| `revalidation_log[]` | **capability-produced** | Written **only** by the single semantic intake/revalidation boundary (§C.5) — one named producer. **Append-only**; prior entries stay readable (ADR-067-B §2.6). Each entry records one intake or revalidation act: the `basis` observed at that act, the Lane-2-local `recorded_at`, whether divergence was detected, and which invalidations it emitted. This is **Lane 2 coordination metadata about SGSL calls, not SGSL content** — which is why it is not SGSL-projected. |
| `capability_findings[]` | **capability-produced** | Exactly one named capability per entry. Merge rule: **union keyed by `(capability_id, finding_id)`, no cross-capability deduplication.** |
| `contradiction_marks[]` | deterministically derived | **Computed by the join function** as a pure function over `capability_findings[]`; **never resolved by Lane 2**. Classified here as derived, not capability-produced: no single capability authors a contradiction — it is a property *of the set*, which is exactly the deterministic-derivation case. |
| `human_gate_decisions[]` | *(structured record — classified at its leaves, §C.4)* | Append-only; one immutable record per gate act, bound to `case_id` **and** to the checkpoint id it was granted against. **The only mixed-authority aggregate in this table**: four leaves are human-only, two are capability-produced. Classifying the aggregate itself would assert a single class its members do not share — see §C.4. |
| `eligibility` | deterministically derived | Pure function over current state. `eligible` \| `blocked{unsatisfied_predicate}`. |
| `obligations` | deterministically derived | Pure function; `satisfied` \| `unsatisfied`. |
| `convergence` | deterministically derived | `{converged, unsatisfied_obligations[]}`. **Signature cannot accept `ExecutionResult`** (ADR-067-C §3.4). |
| `invalidation_marks[]` | deterministically derived | Pure function over `(post_build_proof, basis_comparison)`. Additive; never destructive. |
| `case_status` | deterministically derived | `open` \| `suspended_for_human_gate` \| `converged` \| `executing` \| `awaiting_post_build_proof` \| `closed` \| `reopened`. **`closed` requires the post-build governed resolution condition, never execution status.** |
| `execution_intent` | deterministically derived | Emitted on convergence. Carries `RouteAuthorization` (§C.3) — never a free route field. |
| `execution_result` | **capability-produced** | Written **only** by the build adapter. |
| `post_build_proof` | **capability-produced** | Written **only** by the post-build proof capability. |

**Writing a deterministically-derived field directly is a defect, not a shortcut** (ADR-067-A §1.3).

**Classification attaches to leaf authority-bearing fields, not to containers.** ADR-067-A §1.3 requires every case-state field to belong to **exactly one** class. A structured record whose members carry different authorities cannot satisfy that as a unit, so it is **decomposed to its leaves** and each leaf is classified. This is not a fifth class and not an exemption — it is the same rule applied at the level where authority actually attaches. **Sixteen of the seventeen top-level fields are authority-uniform through all their members** and are classified whole; `human_gate_decisions[]` is the sole exception and is decomposed in §C.4. That gives **22 authority assignments**: 16 whole fields + 6 gate-record leaves.

**Where the derived/produced line falls, and why `seam_id` and `opened_at` land on opposite sides.** ADR-067-A §1.3 defines *deterministically derived* as **computed by a pure function over other fields**. An input that carries information from outside case state — a clock reading, a runtime-supplied id — is therefore **capability-produced**, however mechanical it looks: it must have a named producer, because nothing in the state determines it. `seam_id` is different in kind, not merely in degree: `assert_exemplar_scope()` admits **only** the literal `"e3"`, so the value is fully determined and reproducible and carries no external information. `opened_at`, `granted_at` and `bound_checkpoint_id` each carry information no other field determines, and are produced accordingly.

**Structural absences (AC-14, AC-15, oracle P6/P7).** There is **no** `selected_route` field, **no** `selected_route_reason`, **no** ranking/ordering/scoring/tie-breaking over `observed_competing_sites`, and **no** merged "is it settled?" value collapsing `observation_status` with `authority_status`. These fields do not exist — not nullable, not validated-empty. `authoritative_site` is carried inside `sgsl_projection` verbatim and is never written by Lane 2.

### C.2 — Where AC-14 is enforced, and the transitive-scope problem it must survive

**Enforcement point: the type definition in WS1's contract module**, checked by a test that reads the `CaseState` **type** and rejects any Lane-2-owned field able to hold a route outside `RouteAuthorization`. A prose promise does not discharge this (ADR-067-A §1.2). Lane 1 set the standard by shipping a result type with nowhere to put a choice even by accident.

**The non-obvious case, verified against the shipped Lane 1 contract.** `CaseState.sgsl_projection` is a `SemanticMediationResult`, and that dataclass **does** carry `required_sdlc_artifact: str | None` and `selected_route_reason: str | None` (`sgsl/contract.py:602-603`). A strict reading of oracle **P6** — *"read the `CaseState` type"* — therefore finds two route-shaped fields transitively reachable from case state. This is not a defect in Lane 1 and must not be "fixed" by amending the envelope, which no Lane 2 artifact may do (ADR-067-D §4.4).

The resolution has two limbs, and **the second is a real implementation obligation, not a restatement**:

1. **Scope.** Those fields are labelled `HISTORICAL/SOURCE ONLY (AC-1a)` on the shipped contract — echoed from the wrapped source ruling, and nothing in `sgsl/` computes `selected_route_reason` (`contract.py:530`). `EvaluateSeamResult`, the type that actually answers "what is permitted", carries none of them at all. ADR-067-A §1.2's bar is on a field capable of holding a **Lane-2-selected** route; a verbatim Lane 1 historical field is not one. **AC-14's check is therefore scoped to `CaseState`'s Lane-2-owned fields**, with the projected subtree excluded *by the class assignment that makes it read-only* — and the exclusion is recorded here rather than left implicit, so a proof run does not have to guess.
2. **The projection must be immutable, not conventionally read-only.** Limb 1 holds **only** if no Lane 2 actor can write into the projected subtree. If `sgsl_projection` is mutable, then `selected_route_reason` is exactly the field into which a coordinator could place a choice — and AC-14 would pass a type reading while the boundary leaked at runtime. **WS1 SHALL make the projected subtree structurally immutable** (frozen at construction, with the intake/revalidation step of ADR-067-A §1.3 as the only writer, replacing the value wholesale rather than mutating it in place). **WS3's write-path enforcement SHALL reject any write targeting the projected subtree**, and this rejection is tested (AC-5).

*Provenance:* surfaced during Phase 5 by direct inspection of the shipped contract, not carried from the checkpoint. It is the Lane 2 form of the question PRD-095 AC-1a answered one level down.

### C.3 — `RouteAuthorization`, `ExecutionIntent`, `ExecutionResult` (closes §L Q12)

`e3` projects **two** permitted routes and `human_decision_required: true`, so a coordinator choice would be the natural failure. It is made unrepresentable instead:

```text
RouteAuthorization  =  HumanGateGranted(route, gate_decision_ref)
```

**Exactly one constructor; there is no second.** `HumanGateGranted` is constructible **only** with a reference to a `human_gate_decisions[]` entry **whose bound semantic basis is still current**.

**That currency clause is load-bearing (audit finding P1-2).** Without it, a stale entry still satisfies the constructor, and SEC control **C2** is defeated by exactly the mechanism the SEC note names: *"a gate decision granted against a semantic basis that has since moved is a **replay** even though nobody replayed it."* The rule:

```text
gate decision granted against basis A   →  stays readable as evidence, forever
              ↓  resume, basis moves to B
        authorization goes stale        →  HumanGateGranted NOT constructible from it
              ↓
   new human gate act required if judgment is still needed
```

**The old decision is never deleted** — ADR-067-B §2.6's non-destructiveness governs here too, and the superseded decision is part of the lawful path that must stay readable. It stops being *authorizing* evidence; it does not stop being evidence. Enforcement is the constructor's precondition, not a runtime lint. The coordinator has no constructor available to it, so it cannot select a route even by accident — the same structural containment Lane 1 proved, applied at the seam rather than promised in prose.

**Why one constructor and not two (DA finding P1-A).** An earlier draft added `DeterministicSingleton(route, permitted_set_ref)`, constructible only when `permitted_sdlc_routes` has exactly one member. **No `e3` path can reach it:** `e3` projects two permitted routes (`[ADR, investigation]`) and `human_decision_required: true`. Oracle **P11a-ii** enumerates the coordination surface and matches each construct to an `e3` execution that used it — *"unexercised generality is the finding"* — and P11a-ii is one of the three **non-discretionary** predicates (rule 4), so failing it falsifies the exemplar outright rather than scoring as accepted-with-findings. The single-constructor union is also **stronger** containment, not weaker: for `e3`, a route can only ever originate from a human gate act. `DeterministicSingleton` is recorded here as a **named deferred shape** for a future case that actually projects a singleton permitted set; adding it then is ordinary design, not an expansion trigger.

`ExecutionIntent = {case_id, basis_ref, route_authorization, scope, obligations_at_convergence}`
`ExecutionResult = {intent_ref, status, artifacts[], evidence[]}` — evidence sufficient for post-build proof to identify which prior claim, evidence dependency, or remediation assumption is invalidated (ADR-067-C §3.3).

### C.4 — The gate record's leaves, and the four human-only claims for ratification (Gate L2-H1)

ADR-067-A §1.5 ratified the **taxonomy** and the rule that each human-only claim is ratified individually once a PRD names fields.

**`human_gate_decisions[]` is not itself human-only, and saying it was is the defect this section closes.** One gate record carries **six leaves under two different authorities**. Classifying the aggregate "human-only" while a capability writes two of its members asserts a class the members do not share — and Gate L2-H1 ratifies *this exact boundary*, so it cannot ratify "human-only" for a record a capability partly writes.

```text
   human supplies HG-1…HG-4          runtime supplies timestamp + checkpoint id
              │                                        │
              └──────────────┬───────────────────────┘
                             ▼
              gate-recording capability  ← ATOMIC ASSEMBLER, not author
                             ▼
        append one immutable HumanGateDecision record
```

**The capability assembles and persists the human values; it does not become their author.** That is the principle the taxonomy runs on everywhere else: **authority follows information provenance, not who executes the write.**

**Four human-only leaves — each ratified individually at Gate L2-H1:**

| # | Field | Claim |
|---|---|---|
| **HG-1** | `decision` | `grant` \| `deny`. Human-only: a gate outcome is a human authority act. |
| **HG-2** | `granted_by` | Operator identity. Human-only. **What this proves is attribution, not non-repudiation** — see §C.7. |
| **HG-3** | `rationale` | Human-only: the reasoning is the authority act's substance, not a derivable value. |
| **HG-4** | `selected_route` | Constrained to a member of the projected `permitted_sdlc_routes`. **Human-only, and this is the only lawful way a route is chosen for `e3`** — it is what makes `HumanGateGranted` constructible. |

**Two capability-produced leaves — deliberately *not* part of the Gate L2-H1 ratification ask:**

| # | Leaf | Class and why |
|---|---|---|
| **GC-1** | `granted_at` | capability-produced (gate-recording capability). A machine timestamp is an **external input**, not a pure function over other fields — the same defect corrected on `opened_at` in §C.1. |
| **GC-2** | `bound_checkpoint_id` | capability-produced (same capability). The runtime's own checkpoint id, supplied by the runtime and determined by no case-state field. |

**What "the decision's semantic basis" means — stated so EXEC need not invent it.** §C.3 makes `HumanGateGranted` constructible only from a decision **whose bound semantic basis is still current**. The binding is indirect, and this is the whole of it:

```text
bound_checkpoint_id  ──identifies─▶  the historical CaseState at the gate act
                                             │
                                             └──contains─▶  sgsl_projection  (immutable, §C.2)
```

**The decision's semantic basis *is* the immutable SGSL projection contained in the checkpoint identified by `bound_checkpoint_id`. No separate Lane-2-minted semantic identity is introduced** — which is what keeps this congruent with ADR-067-D §4.4's bar on minting identity locally, and why closing this gap needed a *definition* rather than a new field. `ExecutionIntent.basis_ref` (§C.3) denotes the same thing by the same route.

### C.5 — One SGSL access boundary (audit finding P1-1)

An earlier draft said `semantic_mediation` is *"called **once** as sole Lane 1 intake."* That is wrong and self-contradicting: **ADR-067-D §4.5 requires it to run again on every resume**, and ADR-067-C §3.4's own diagram names a post-build *"SGSL RE-EVALUATION"* step. ADR-067-A §1.3 already anticipated this — it names the writer of SGSL-projected fields as *"the intake **or revalidation** step, not intake alone."*

The invariant is **not** call-count. It is **call-site count**:

```text
                 semantic intake/revalidation boundary          ← exactly ONE module,
                              │                                    exactly ONE call site
             ┌────────────────┼────────────────┐
             ▼                ▼                ▼
      initial intake       resume          post-build
          (E2)              (E7)              (E9)
             └────────────────┴────────────────┘
                              ↓
                     semantic_mediation(...)
```

**Why this matters more than wording.** With "called once" as the stated rule, WS7 (resume) and WS9 (post-build proof) each need Lane 1 again and have no sanctioned route to it — so each grows its own call, and Lane 2 acquires multiple independent SGSL consumers. That is threat **T6**, *"an accidental second SGSL,"* arriving by drift rather than by decision. AC-2 therefore checks that `semantic_mediation` has **exactly one call site**, and treats a second caller as falsifying — not merely a direct `query_governance` call.

### C.6 — What `sgsl_basis` actually is, and what comparison is well-formed (audit finding P1-4)

**Verified provenance of every member.** An earlier draft listed `sgsl_basis` as `{graph_version, ruling_schema_version, mediated_at}` and classified the whole thing SGSL-projected. Direct inspection of the shipped contract corrects this:

| Member | Upstream source | Status |
|---|---|---|
| `graph_version` | `SemanticMediationResult.derivation_provenance.graph_version` (`sgsl/contract.py:146`) | SGSL-sourced, **nullable upstream** |
| `ruling_schema_version` | `.derivation_provenance.ruling_schema_version` (`sgsl/contract.py:147`) | SGSL-sourced, **nullable upstream** |
| ~~`mediated_at`~~ | **none — the envelope carries no timestamp field of any kind** | **Removed.** A grep of `sgsl/contract.py` for `mediated_at`/`timestamp`/`generated_at`/`datetime` returns **zero hits**. Lane 2 would have been minting it locally, so it could not be SGSL-projected. It now lives as `recorded_at` on a `revalidation_log[]` entry, which is Lane-2-owned by construction. |

**Therefore `sgsl_basis` is two nullable version strings and nothing else** — a *derived convenience summary* of the projection, explicitly **not** semantic identity (§C.1 classifies it deterministically derived for exactly this reason). It records what basis the persisted projection *claims*. It **cannot independently reconstruct or prove** the graph artifact that was actually read — there is no digest anywhere in the envelope (threat **T4**, verification finding **V-1**). *That limitation is precisely why ADR-067-D ruled for mandatory re-evaluation rather than a snapshot-identity mechanism.* No acceptance criterion may lean on `sgsl_basis` as though it carried identity it does not have.

**The well-formed comparison.** `sgsl_projection` is a governed envelope; `sgsl_basis` is two version strings. Diffing one against the other is not a meaningful operation, and AC-3 no longer asks for it. The two checks AC-3 actually specifies:

```text
  persisted sgsl_projection ──── (i) fidelity: nothing Lane 2 modified,
            │                        normalized, re-shaped, or re-derived
            │  resume
            ▼
  fresh semantic_mediation(...)
            │
            ▼
  (ii) semantic comparison
            ├─ equivalent → continue
            └─ divergent  → invalidate affected state (ADR-067-B §2.5),
                             and stale gate decisions stop authorizing (§C.3)
```

**Reconciling the oracle's wording with RULING-2.** Oracle **P5** says compare *"not against a fresh call."* ADR-067-D §4.5 mandates a fresh call. These are not in conflict, and a proof run will trip on it if the distinction is left implicit: P5's prohibition governs the **fidelity** check — byte-equality against a fresh call is the wrong test for fidelity, because the graph may legitimately have evolved. The fresh call is the mechanism for the **divergence** check, which is a different question. Check (i) asks *did Lane 2 alter what it was given*; check (ii) asks *has the basis moved*.

### C.7 — What `granted_by` proves (audit finding, SEC T2)

Appendix A item 2 specifies a CLI (`grant-gate` / `deny-gate`) and §C.4 makes `granted_by` human-only. The PRD must not leave the strength of that claim to EXEC's inference, because **SEC T2 is a P1 threat**.

**The claim is downgraded to what the exemplar actually proves.** A CLI invocation supplying an operator identity yields **attribution**, not non-repudiation: anyone able to run the command can supply the value. Calling it non-repudiation would assert a control the exemplar does not implement.

**What the exemplar does prove, and it is not nothing:** the decision is bound to `case_id` **and** to the checkpoint id it was granted against (SEC **C2**), and it **stops authorizing** when its basis moves (§C.3). That defeats the *replay* half of T2 — a genuine decision re-applied against changed facts — which is the half the SEC note calls out as arriving without an attacker. It does not defeat the *forgery* half.

**Recorded as a deferred risk**, with direct precedent in this arc: the SEC note already carries `independent repository change-control` as an **inherited anti-requirement**, on the reasoning that under a single maintainer such a control *"manufactur[es] the appearance of independent review."* A `--granted-by` flag under a single maintainer manufactures the appearance of authenticated identity in exactly the same way. **Trigger to address:** a second human contributor, autonomous merge/write capability, the harness materially gating production work, or expansion beyond the exemplar — the same trigger set as Amendment 1.

## Appendix D: FIB §N admission questions — dispositions

| §N | Question | Disposition |
|---|---|---|
| 1 | Minimum durable `CaseState` | Appendix C |
| 2 | Which fields projected vs. semantically owned by Lane 1 | ADR-067-A §1.4 (all SGSL meaning stays Lane 1's); assignment in Appendix C |
| 3 | Which capabilities eligible under which predicates | WS4 (EXEC names the predicate set) |
| 4 | Which may execute concurrently | WS5 — the fan-out set proven by AC-6 |
| 5 | Reducer/merge rule for multiply-produced fields | Appendix C: union keyed by `(capability_id, finding_id)`, contradictions preserved |
| 6 | Fields writable only by human or specialist authority | Appendix C §C.4 (HG-1…HG-4) → Gate L2-H1 |
| 7 | What constitutes a blocking contradiction | `contradiction_marks[]` present ⇒ dependent obligations `unsatisfied`; EXEC names the dependency map |
| 8 | What state constitutes convergence | ADR-067-C §3.1 + `convergence` field; AC-10 |
| 9 | What is persisted when the case pauses | Pending gate, preserved evidence, required authority, full `CaseState` (AC-7) |
| 10 | What happens after restart | AC-8 — re-run, compare, invalidate, **then** progress |
| 11 | What becomes stale on invalidation | Appendix A item 3 — the pure mapping to `invalidation_marks` |
| 12 | How selective reopening is proven without rerunning lawful work | AC-13 / oracle P2 — unaffected findings retain **original** derivation |
| 13 | What evidence would show the runtime insufficient | AC-18 pin makes this answerable at all; AC-19 is the concrete trigger |
| 14 | What prevents Lane 2 assuming Lane 3 responsibilities | ADR-067-C §3.2/§3.5 — replaceable adapter, no build-internal coupling, Lane 3's gate shut |

## Appendix E: Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-09-02 | Initial draft. Phase 5 of the `lane-2-control-plane` feature pipeline. Closes §L Q1, Q6, Q8, Q10, Q12; cites ADR-067-A/B/C/D by stable identifier; AC traced to §E E1–E10 and the frozen oracle's 14 checks. |
| v0.2 | 2026-09-02 | Phase-5 verification: §C.2 transitive-scope problem found by direct inspection of the shipped Lane 1 contract (`sgsl/contract.py:602-603`) — projected subtree made structurally immutable, write rejection tested. |
| v0.3 | 2026-09-02 | DA review applied — 2 P1, 2 P2, 2 P3. No P0. See §8. |
| v0.4 | 2026-09-02 | Second audit applied — 5 P1 + 1 P1/P2 + 3 minor, all substantiated before patching. New §C.5 (one SGSL access boundary), §C.6 (`sgsl_basis` provenance + well-formed comparison), §C.7 (`granted_by` posture). `sgsl_basis_history` → `revalidation_log[]`; `mediated_at` removed as unsourced. No P0; no architectural drift. |
| v0.5 | 2026-09-02 | Third audit applied — 3 P1 + 1 P2, all substantiated. `RouteAuthorization` two-constructor residue removed from AC-14/DoD; `sgsl_basis` → deterministically derived; `opened_at` → capability-produced (plus `granted_at`/`bound_checkpoint_id`, same defect, found while verifying); AC-3 fidelity made non-tautological; the derived/produced line stated explicitly. No P0. |
| v0.6 | 2026-09-02 | Fourth audit applied — 2 P1 + 1 P3, all substantiated. `human_gate_decisions[]` classified at its **leaves** (4 human-only + 2 capability-produced) rather than as a mixed-authority aggregate; the gate-recording capability defined as atomic assembler, not author; the decision's semantic basis defined as the projection inside the checkpoint `bound_checkpoint_id` identifies; version-history ordering corrected. Authority assignments: **22** = 16 whole fields + 6 gate leaves. No P0. |
| **v1.0** | 2026-09-02 | **`prd-approved` PASSED.** Human scope authority approved the PRD after one DA review + three independent audits, all zero-P0. Status frozen for handoff to `/build PRD-096`. `U-1` (recording the AC-19 interpretation of ADR-067-B §2.8 upstream) remains **open** and does not block the handoff. |
