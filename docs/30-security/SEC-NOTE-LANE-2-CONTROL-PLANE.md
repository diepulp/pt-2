# SEC Note: Lane 2 Coordination Plane — Loyalty / RS→Loyalty `e3` Exemplar

**Feature:** `lane-2-control-plane`
**Scope authority:** `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` (ratified 2026-09-02), §J item 3
**Date:** 2026-09-02
**Status:** Draft — awaiting `sec-approved`
**Precedent:** `SEC-NOTE-ORG-GRAPH-RETROFIT.md`

---

## Why this note is REQUIRED where the previous lane's was skipped

`sgsl-e3-exemplar` was permitted to skip its SEC note on the reasoning that its threat content was already carried by its FIB and ADR-065. That reasoning does not transfer, for one concrete reason:

> **Both predecessor arcs were zero-persistence. This is the first arc in the family to write durable state.**

A store of governance-derived conclusions that survives process restart is a different security object from a function that recomputes them on every call. It can go stale, it can be written by the wrong actor, it can be replayed, and — the dominant threat — it can quietly start being *consulted as authority* instead of as a cache. FIB §J item 3 names four threats; analysis adds four more.

---

## Assets (What Must Be Protected)

| Asset | Classification | Justification |
|---|---|---|
| Persisted `CaseState` (durable checkpoint) | Governance / Operational | Holds governance-derived conclusions, evidence references, and human-gate outcomes across restarts. Corruption or drift changes what the harness believes is lawful. |
| Human-gate decisions recorded in a suspended case | Governance / Audit | A gate outcome is a human authority act. Non-repudiation matters: a forged or replayed one manufactures authority that no human granted. |
| The `SemanticMediationResult` basis a case reasoned from | Governance | Answers *"what governed state was this reasoning based on?"* If it cannot be established on resume, every downstream conclusion is unfalsifiable. |
| Lane 1 authority boundary (`semantic_mediation` as sole intake) | Governance | The structural containment that keeps Lane 2 from becoming a second SGSL. |
| `tools/organism-graph/` substrate (read-only to this feature) | Governance | Amending it would break both predecessor arcs' containment proofs. |
| `ExecutionIntent` / `ExecutionResult` at the Lane 3 seam | Operational | The boundary where "work succeeded" must not silently become "case resolved". |

**No PII, no financial values, no credentials, no casino-scoped tenant data.** This feature touches zero application tables.

---

## Threats (What Could Go Wrong)

| # | Threat | Impact | Likelihood | Priority |
|---|---|---|---|---|
| T1 | Checkpoint becomes a shadow governance database | High | **High** | **P1** |
| T2 | Forged or replayed human-gate decision on resume | High | Medium | **P1** |
| T3 | Unbounded write authority over the checkpoint | High | Medium | **P1** |
| T4 | Stale semantic basis undetectable on resume | High | **High** | **P1** |
| T5 | Authority capture via `CaseState` (ADR-065 T1 analogue) | High | Low | **P1** |
| T6 | Lane 2 becomes an accidental second SGSL | High | Medium | P2 |
| T7 | Execution success mistaken for governed resolution | Medium | Medium | P2 |
| T8 | Filesystem-layering rule silently widened by a new module | Medium | Low | P3 |

### Threat Details

**T1 — Checkpoint-as-shadow-governance-database** *(FIB §J item 3, named)*
- **Description:** The checkpoint accumulates governance conclusions and, over time, is read as the answer rather than re-derived from Lane 1. The constitution stops being the source of truth for anything a case has already touched.
- **Attack vector:** No attacker required — this is drift, which is why likelihood is High. Any code path that reads `CaseState` where it should call `semantic_mediation` widens it by one step.
- **Impact:** Directly breaks invariant line 1, *"the constitution is static authority."* The graph's own posture is *"Git is the master record; the graph is a cache"* — a persisted case must inherit that posture, not escape it.

**T2 — Forged or replayed human-gate decision on resume** *(FIB §J item 3, named)*
- **Description:** A suspended case resumes carrying a human-gate outcome that no human granted for *this* case at *this* state — either fabricated, or a genuine earlier decision replayed against changed facts.
- **Attack vector:** Writing the gate-outcome field directly; or resuming a forked/restored checkpoint whose gate decision predates evidence that would have changed it.
- **Impact:** Manufactured human authority. This is the most severe class in the arc, because FIB §15 routes constitutional-identity questions to a human precisely so they are *not* machine-resolvable.

**T3 — Unbounded write authority over the checkpoint** *(FIB §J item 3, named)*
- **Description:** Any capability can write any `CaseState` field, so the mutation-authority matrix exists on paper only.
- **Attack vector:** A capability writing outside its authorized field set during fan-out (§E.4) or join (§E.5).
- **Impact:** Collapses D-A. Contradictions get flattened, competing sites get quietly resolved, and the case's provenance stops being reconstructable.

**T4 — Stale semantic basis undetectable on resume** *(added by Phase 2 verification V-1)*
- **Description:** A persisted envelope records `graph_version` and `ruling_schema_version` as **strings only**. The ratified schema carries no `sha`, `digest`, or `hash` field anywhere, while the steward ruling carries five content digests. A resumed case therefore cannot detect that the graph artifact **moved** while `graph_version` stayed `0.1.0`.
- **Attack vector:** No attacker required — ordinary artifact evolution between suspend and resume.
- **Impact:** The case reasons from a basis it believes is current and cannot prove is. Immaterial for a live in-process call; **material the moment state is persisted**, which is this feature's defining change.

**T5 — Authority capture via `CaseState`** *(ADR-065 threat T1, inherited)*
- **Description:** Lane 2 ranks, orders, scores, or tie-breaks `observed_competing_sites`, or collapses `observation_status` and `authority_status` into one "is it settled?" value — inferring an `authoritative_site` that no human ratified.
- **Attack vector:** A reducer, a sort for display, a convenience boolean, or an LLM asked "which of these is authoritative?"
- **Impact:** Ratifying an `authoritative_site` is a human constitutional act reserved to a **different FIB's gate**. Inferring one here bypasses that gate entirely.

**T6 — Lane 2 becomes an accidental second SGSL**
- **Description:** Lane 2 orchestrates `query_governance` / `evaluate_seam` / `get_evidence` directly instead of consuming the one assembled envelope.
- **Attack vector:** Convenience — a field the envelope doesn't carry, reached for directly.
- **Impact:** Named and forbidden verbatim by the assembler directive §9: it *"would leak semantic-composition responsibility into the coordination plane."*

**T7 — Execution success mistaken for governed resolution**
- **Description:** A case closes because the build pipeline returned success.
- **Attack vector:** A convergence predicate that reads `ExecutionResult.ok`.
- **Impact:** §Q states this as one of two halves the proof oracle must be able to falsify. It is a governance-bypass, not merely a logic bug.

**T8 — Filesystem-layering rule silently widened**
- **Description:** DEC-096-13 forbids direct filesystem I/O in `sgsl/*.py`, enforced package-wide by `test_f_sgsl_package_performs_no_filesystem_io`. Lane 2's checkpointer **must** do I/O. If Lane 2's module is placed under `sgsl/`, the guard either fails or gets relaxed.
- **Attack vector:** Placing the coordination module inside `sgsl/` for import convenience.
- **Impact:** Relaxing the guard would repeat the exact history it was written to prevent — AC-5 silently encoded two invariants for the life of the package and the available quick fix would have collapsed the ambiguity in the weaker direction, with no decision record.

---

## Controls (How We Mitigate)

| Threat | Control | Implementation |
|---|---|---|
| T1 | **C1** — Checkpoint is a cache, never an authority | Placement bar + re-derivation rule (below) |
| T2 | **C2** — Human-gate decisions bound to case + state on resume | ADR candidate D-A (human-only mutation rule) |
| T3 | **C3** — Per-field mutation authority, enforced not documented | ADR candidate D-A |
| T4 | **C4** — Semantic-snapshot identity established on resume | ADR candidate **D-G** |
| T5 | **C5** — Structural absence of ranking and of a selected-route field | `CaseState` schema shape (FIB §G) |
| T6 | **C6** — `semantic_mediation()` as sole Lane 1 intake | Import/call-site containment |
| T7 | **C7** — Convergence predicate may not accept execution success alone | ADR candidate D-F |
| T8 | **C8** — Lane 2 module placed outside `sgsl/` | Placement decision (EXEC, §L Q9) |

### Control Details

**C1 — Checkpoint is a cache, never an authority.** *Preventive + structural.*
Two limbs. **Placement:** the checkpoint store may not be created inside the PT-2 Supabase application database (Phase 0 bar — doing so requires an SRM entry, migration and RLS, none of which this FIB authorizes; it is logged as an expansion trigger, not an EXEC detail). **Re-derivation:** governance meaning is re-obtained from `semantic_mediation()`, never read back out of `CaseState` as if it were the source. This is the persisted-case form of the graph's own *"Git is the master record; the graph is a cache."*

**C2 — Human-gate decision binding.** *Preventive.*
A recorded gate outcome must be bound to the case identity **and** to the state it was granted against, so a resume can tell "this human decided this, here" from "a decision exists in this file." Frozen by D-A's human-only mutation rule. Note the interaction with C4: a gate decision granted against a semantic basis that has since moved is a **replay** even though nobody replayed it.

**C3 — Per-field mutation authority.** *Preventive.*
Each `CaseState` field carries an authoritative source, permitted producer, deterministic derivation rule, or human-only rule (FIB §F). §E.4's *"each capability may write only the case-state fields it is authorized to produce"* is the enforcement point, not the aspiration.

**C4 — Semantic-snapshot identity on resume.** *Detective.*
Closes T4. **Lane 2 may not mint digests locally** — §I.2 is explicit that absent mechanical facts or snapshot identity *"must return to the appropriate Lane 1 re-ratification authority,"* and any `SemanticMediationResult` shape change is a **Gate H9 re-ratification act** (precedent: H9 was re-ratified once). Two lawful shapes: **mandatory re-evaluation on resume** (needs no new Lane 1 field — cheapest, and available today), or a **ratified digest mechanism** (requires Lane 1 re-ratification). D-G decides which; this note records only that leaving T4 uncontrolled is not an option.

**C5 — Structural absence.** *Preventive, structural — the strongest form available.*
`CaseState` must have **no field able to hold a Lane-2-selected governance route** — not a null one, not a validated-empty one — and must expose **no ranking, ordering, scoring or tie-breaking** over `observed_competing_sites`, and must never collapse `observation_status` with `authority_status`. Lane 1 set this standard: `evaluate_seam`'s shipped result type has nowhere to put a choice even by accident, which is a stronger proof than any runtime check. Lane 2 inherits the standard, not merely the intent.

**C6 — Sole Lane 1 intake.** *Preventive.*
Lane 2 calls `semantic_mediation(subject, seam_id)` and nothing else in `sgsl/`. Note the assembler calls `get_evidence` **zero** times by design — `evidence` is `query_governance`'s own `traversal_evidence` verbatim, because the ratified schema's field description forbids inventing evidence that does not exist upstream. A Lane 2 that "just needs `get_evidence`" is T6 in progress.

**C7 — Convergence is a governance predicate.** *Preventive.*
Convergence is a predicate over case state and obligations, **not** "all nodes executed" and **not** `ExecutionResult.ok`. D-F freezes that execution success alone does not close a governed case; §Q requires the oracle **check** this rather than assert it.

**C8 — Placement outside `sgsl/`.** *Preventive.*
Lane 2's module does legitimate filesystem I/O (checkpointing) and therefore must not live under `sgsl/`, where DEC-096-13 forbids it. Convergent with C6: the same placement that keeps the layering guard intact also keeps Lane 2 from being structurally mistaken for a second SGSL.

---

## Deferred Risks (Explicitly Accepted for the `e3` Exemplar)

| Risk | Reason for Deferral | Trigger to Address |
|---|---|---|
| Envelope carries no tamper-evidence (T4 root cause) | Adding digests to `SemanticMediationResult` is a Gate H9 **re-ratification act**, not an EXEC fix. The exemplar can control T4 via mandatory re-evaluation on resume instead. | D-G resolving toward a digest mechanism; or any Lane 2 case persisted across a graph-artifact change |
| No cross-case isolation | Single-case exemplar by construction; cross-case scheduling is a §K expansion trigger | A second remediation case — which requires a successor FIB anyway |
| Independent repository change-control for constitutional paths | **Inherited anti-requirement.** Under a single maintainer, branch protection / CODEOWNERS routes review to the same human who authored the change — manufacturing the *appearance* of independent review. Recorded as deferred-on-the-record by SEC-NOTE-ORG-GRAPH-RETROFIT Disposition Amendment 1. | Any Amendment 1 revisit trigger: a second human contributor, autonomous merge/write capability, the harness materially gating production work, or expansion beyond the exemplar. Re-check with `tools/organism-graph/check_constitutional_change_control.py` |
| No replay/observability UI for suspended cases | Generalized replay and observability UX are §G exclusions and §K triggers | A ratified successor directive |

---

## Data Storage Justification

**This is the section that distinguishes this feature from its two predecessors.** They stored nothing outside version control. This one persists durable case state.

| Field class | Storage form | Justification |
|---|---|---|
| `CaseState` governance projections (from `SemanticMediationResult`) | Plaintext, in a non-application store outside the PT-2 database | Not secret; the risk is **integrity and staleness**, not confidentiality. Encryption would address neither. T1/T4 controls carry the load. |
| Human-gate decisions and their authority context | Plaintext, bound to case identity + state | Must be auditable and non-repudiable; hashing would defeat the audit purpose. Integrity via C2. |
| Evidence references (`{path, anchor}` citations) | Plaintext references, never inlined copies | The ratified schema carries citations verbatim from existing sources. Copying evidence bodies into the checkpoint would create a second evidence model — forbidden for the same reason `get_evidence` was contained in Lane 1. |
| Semantic-basis identity (version strings today) | Plaintext | **Known insufficient — this is T4.** See C4 and the deferred-risks table. |
| PII / financial / credentials | **Not stored** | None exist in this feature's data model. |

The predecessor's framing carries forward and extends: *artifacts in version control ARE the security assets.* Here, **the checkpoint joins them** — it is not a runtime cache of user data but a persisted record of governance reasoning, and it must be tamper-evident and provenance-bearing for the same reason the graph is.

---

## RLS Summary

**N/A — no tables.** This feature creates and touches zero database tables; there is no CRUD surface and therefore no RLS policy. Casino-scoped tenancy (ADR-015/020/024/030) does not apply.

Recorded explicitly so the absence is a **decision, not an omission** — and reinforced by C1's placement bar: if the checkpoint store were ever placed in the PT-2 application database, this section would stop being N/A and the feature would need an SRM entry, a migration, and RLS policy. That is precisely why the bar exists at Phase 0 rather than being left to EXEC.

---

## Validation Gate: `sec-approved`

**Posture:** `security_posture: conditionally_sound`. Several controls are **implementation obligations** attached to named ADR candidates, not yet-present controls; they become enforceable only when those candidates are frozen.

- [x] Assets classified; no PII / financial / credential surface
- [x] All four threats named by FIB §J item 3 modeled (T1, T2, T3, T8)
- [x] Four further threats added by analysis (T4 from Phase 2 verification V-1; T5 inherited from ADR-065; T6 from assembler directive §9; T7 from §Q)
- [x] Each threat has a control or an explicit deferral
- [x] The dominant threats (T1 shadow-database, T4 stale basis, T5 authority capture) have **preventive or structural** controls, not documentary ones
- [x] Storage justified for the arc's first durable state; RLS absence recorded as a decision
- [ ] **Implementation obligations to realize before the exemplar can ship:**
  - [ ] **C1** placement + re-derivation rule (bar set at Phase 0; enforcement point is EXEC, §L Q4)
  - [ ] **C2 / C3** human-gate binding and per-field mutation authority — blocked on **D-A**
  - [ ] **C4** semantic-snapshot identity on resume — blocked on **D-G**
  - [ ] **C5** structural absence in the `CaseState` schema — blocked on **D-B**; downstream ADR/PRD must state *where* it is enforced
  - [ ] **C7** convergence predicate excludes execution-success-alone — blocked on **D-F**
  - [ ] **C8** module placement outside `sgsl/` — EXEC, §L Q9

**AC-5 status note.** FIB §J item 3 lists *"filesystem-access posture for `sgsl/`-adjacent modules (the live AC-5 question)"* as a threat to assess. It was written 2026-09-01, before EXEC-096 closed. **That question is no longer live:** `GATE_COMPLETION` was signed PASS 2026-09-02, DEC-096-13 froze the layering rule, the `sgsl/` package is verified filesystem-clean (acquisition delegated to `load_semantic_mediation_schema`), and `test_f_sgsl_package_performs_no_filesystem_io` enforces it package-wide. What survives is not the question but **the rule** — carried here as T8/C8, whose live edge is Lane 2's placement, not Lane 1's cleanliness.
