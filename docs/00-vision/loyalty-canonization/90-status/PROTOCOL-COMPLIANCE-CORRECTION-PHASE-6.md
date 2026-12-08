---
arc: loyalty-accrual-architecture-discovery
phase: 6 (INTEGRITY HOLD — correction note, no gate)
date: 2026-09-19
status: assurance artifact (FIB §8.3: no human gate). Corrects a *stated cause*, not a ruling.
corrects: `fail-hold-disposition-phase-6.md` — its attribution of the Phase-6 semantic failure to a missing harness layer
trigger: the user asked whether LoyaltyService ever underwent a SIGP audit or was inducted into the SRL, and put the thesis that the semantic failure is a failure to follow established system protocol
alters: nothing. No frozen ruling, no boundary item, no terminal §13 entry, no fixture oracle.
---

# Protocol Compliance Correction (Phase 6 hold cause)

## 0. What this note does and does not do

**Does:** answer two factual questions against the repository, and amend the *stated cause* of the INTEGRITY HOLD.

**Does not:** resume Phase 6, reopen any frozen ruling (H-6, H-3, H-2, H-1, H-4.4 + containment), take any of the six audit §6 decisions, or change the fixture oracle
(`docs/00-vision/agentic-loop/SGSL/30-reference/LOYALTY-PHASE6-INTEGRITY-FIXTURE/INTEGRITY-ORACLE.yaml`, FROZEN).
The hold itself is **not** disturbed. Its justification is narrowed.

---

## 1. Question 1 — Did LoyaltyService undergo a SIGP audit?

**No.** A SIGP-*style* diagnosis was written. The protocol was never executed to completion and the review was never admitted.

The diagnosis states its own status honestly: *"Status: Diagnostic (SIGP-style). Candidate register entry **SIGP-003 (Loyalty)**"*
(`docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md:3`). It carries a `§5 Disposition (SIGP outputs)` naming the three SIGP §5 required outputs.

| SIGP requirement | State in the repository |
|---|---|
| Admitted to the review registry | `docs/70-governance/SIGP/reviews/` holds **only** SIGP-001 (post-wave-2) and SIGP-002 (table-lifecycle). No SIGP-003 artifact exists. |
| Companion Zachman YAML (§`SIGP_ZACHMAN_COMPANION_TEMPLATE.yaml`) | SIGP-001 and SIGP-002 each have one. No `SIGP-003-zachman.yaml`. |
| §5.3 Canonicalization Directive (diagnosis §5 item 1: valuation/liability L-01/L-02/L-05) | Never authored. It is **Phase 0** of `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md`, downstream of a gate that never opened. |
| §5.2 Semantic Risk Register entries (diagnosis §5 item 2: L-03…L-10) | No register artifact exists anywhere under `docs/` (`find -iname '*RISK-REGISTER*'` → empty). |
| §5.1 Semantic Clearance (diagnosis §5 item 3: L-11…L-14, incl. **L-14 SRL bindings**) | Never issued. |
| Acceptance | `docs/issues/loyalty-split-brain/SYSTEM-CANON-PROPAGATION-REGISTER.yaml:72` — `active_program: loyalty_canonization # SIGP-003 (candidate)`. Still *candidate*. |

The remediation program's own entry condition is a flowchart node reading `SIGP-003 accepted`
(`docs/issues/loyalty-split-brain/LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md:113`). It never fired. The program proceeded regardless.

**This arc then removed the step explicitly.** Recorded in our own ledger:

- `LEDGER.md:39` — Phase 2 Step A collapsed to one advisory, *"drop the per-row CD classification, **SIGP** and decay mapping"*.
- The delivered advisory confirms it in its scope line: `docs/00-vision/loyalty-canonization/40-deliverables/expert-advisories/SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md:8` — *"no SIGP disposition"*.
- The arc's governing authority document, `../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md`, mentions **neither SIGP nor SRL** (zero occurrences). The arc never bound itself to either protocol.

---

## 2. Question 2 — Was LoyaltyService inducted into the SRL?

**No**, unambiguously.

- The registry holds exactly one extension, **SRL-TIA-001**. `docs/20-architecture/SRL-CHANGE-LOG.md` records only TIA at 1.0.0 and 1.0.1.
- The arc already established this: `docs/00-vision/loyalty-canonization/30-references/ADR-DECISION-INVENTORY.md:176` (DI-78) — *"registry holds only SRL-TIA-001 … no loyalty SRL exists (grep `SRL-LOY`: none); 'theo', 'accrual basis', 'balance' are unadmitted"*.
- `SRL-LOY-001` and `SRL-RS-001` exist only as **planned successor acts**, deferred until after H-4 and H-5 (`PHASE-6-RULINGS.md:93`; `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:33`; `SESSION-HANDOFF-2026-09-18-S4.md:36`).
- The Rule 8 preflight scanner `scripts/semantic/srl_intake_lint.py@0.1.0` carries hard-fail rules HF-01…HF-08. **All eight are TIA drop vocabulary.** No loyalty hard-fail list exists; `SEMANTIC-AND-SCOPE-INTEGRITY-AUDIT.md` §4 asks for one to be seeded.

---

## 3. The findings map onto protocol passes that were never run

`docs/70-governance/SIGP/SEMANTIC_INTEGRITY_GOVERNANCE_PROTOCOL.md` §4.1 makes the review **mandatory**, not advisory, on at least four counts for this arc: item 4 (loyalty aggregates), item 7 (a new domain term affecting authority, lifecycle or attribution — `settled_theo`, `settlement_state`, `accrual_disposition`), item 9 (a bounded-context boundary crossing), item 10 (two services appearing to own the same operational fact).

| Audit finding | Existing control that asks for it |
|---|---|
| SA-1 `settled`, SA-3 `projection`, SA-4 `eligibility`, SA-5 `complete` | §7.5 Vocabulary Integrity Audit — *"Which terms are overloaded? Does the same term mean different things in code, UI, docs…?"*; §8 fracture type **Vocabulary Overload** |
| SA-3 `balance_projection` class misfit (stored, locked, redemption guard — classed `derived_surface_value`) | §7.6 Projection Dependency Audit — fracture sign *"derived tables becoming de facto source of truth"*; §7.1 Authority Audit |
| SC-1 `house_edge` meaning moved to PM while `game_settings` is CasinoService's | §7.2 Aggregate Ownership Audit; §8 fracture type **Domain Boundary Leak** |
| SC-2 / SC-6 sideways and downstream creep | §7.3 Propagation Integrity Audit; §9 Step 6 **Define Containment** |
| E-1 ledger inserters conflated with balance writers | §7.1 — *"derived values treated as authored facts"*; the writer-vs-author distinction is that pass's central question |

The **ordering** was also inverted against written governance. `docs/70-governance/EXEMPLAR_SLICE_DISCIPLINE.md:232` (status **Adopted**):

> *"A SIGP review should precede exemplar selection … The exemplar should not be selected until semantic fractures in the mechanism are either resolved or explicitly registered with containment."*

This arc froze H-1/H-2/H-3/H-4.4 first and swept for collisions second. That inversion **is** the mechanism the disposition doc describes as *"achieved local consistency first, then discovered global conflicts afterward."*

---

## 4. Amendment to the stated cause of the hold

`fail-hold-disposition-phase-6.md` attributes the failure to *"the next missing layer of the agentic architecture"* and requests four harness capabilities. Against the evidence above, that attribution is **half right**.

| Requested capability | Verdict |
|---|---|
| 1. Semantic retrieval layer | **Genuinely missing.** SIGP §7.5 asks the right question but supplies no recall mechanism; a reviewer must already hold that ADR-053/054/058 reserve *settled*. `DETECTION-AND-TOOLING-EVIDENCE.md` substantiates this (precision failure on broad terms). |
| 2. Holistic typed graph (owner / writer / consumer / ADR) | **Already specified as protocol.** SIGP §7.1/§7.2 and SRL Rule 1 ("a term without an SRM owner is not canonical") require exactly these resolutions. Not mechanized — but not undiscovered. |
| 3. Deterministic scope/semantic gates | **Already specified and already built once.** SIGP §8's ten fracture types contain every category the sweep produced; SRL Rule 8 + `srl_intake_lint.py` is the working deterministic guardrail — scoped to TIA only. |
| 4. Independent adversarial lanes | **Genuinely missing** as topology. |

The audit's §3 wording *"The audit already discovered the first rule set"* should read **rediscovered**. Corrected cause statement:

> The Phase-6 semantic failure is, in the first instance, the **non-execution of two existing protocols** — SIGP (§4.1 mandatory triggers; §7 diagnostic passes; §5 required outputs) and SRL induction with its Rule 8 preflight. The harness gap is real for semantic **recall** and for **independent lanes**; it is not the origin of the fracture. The origin is that a required, twice-exercised protocol was skipped, and the skip is recorded at `LEDGER.md:39`.

### 4.1 Why the protocol was skippable

This is not a lapse in isolation; it is a recurrence of the arc's own diagnosis.

- SIGP's status line is **"Proposed canonical protocol"** (`SEMANTIC_INTEGRITY_GOVERNANCE_PROTOCOL.md:4`, dated 2026-05-17). It is referenced by `EXEMPLAR_SLICE_DISCIPLINE.md:6`/`:232` and one SLAD line, and is wired into **no** pipeline gate — `FEATURE-DEVELOPMENT-GATE.md` does not mention it.
- The registry is not mechanically maintained: SIGP-001 exists **twice, byte-identical**, at `reviews/SIGP-001-…md` and `reviews/post-wave-2/SIGP-001-…md`; a third protocol artifact, `docs/issues/rating-slip/avg-aggregation-problem/SIGP-AVG-BET-FINDINGS-001.md` (2026-05-25), is *"Draft — pending human sign-off"* and filed outside the registry entirely.
- TIA is the counterexample. It reached `CANONICAL` because someone wrote `srl_intake_lint.py`. The difference between TIA and Loyalty is not review quality; it is one executable artifact.

This is precisely the **missing-control substrate** mechanism named in `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md`: an authority that exists in prose, has no enforcing artifact, and is therefore routed around at the point of need. The protocol written to stop the disease was consumed by the disease.

---

## 5. Consequence for the harness acceptance criterion

The disposition doc's acceptance criterion — replay the pre-sweep artifacts and independently rediscover the known defects — remains valid and is **not** amended here. One addition is proposed, not decided:

> A harness that rediscovers SA-1…SC-6 **without also making SIGP unskippable** reproduces this failure one abstraction higher. Capability 3 ("deterministic gates … should fail closed before human ratification") is satisfied only when the gate is an artifact that runs, not a pass a reviewer is trusted to remember.

Cheapest concrete form, for the tooling arc to weigh: generalize `srl_intake_lint.py` from a TIA-hardcoded `HARD_FAIL_RULES` table to a per-domain rule set, and seed the loyalty set with SA-1…SA-5 as the audit §4 already requests.

---

## 6. Successor acts (out-of-arc; none performed here)

1. **SIGP-003 disposition** — either admit the loyalty diagnosis to `docs/70-governance/SIGP/reviews/` with its Zachman companion and its three §5 outputs, or record it as formally withdrawn. It must not remain `candidate` indefinitely.
2. **SIGP enforcement** — decide whether SIGP graduates from *Proposed* to *Adopted* and is wired into `FEATURE-DEVELOPMENT-GATE.md`. Owner: governance, not this arc.
3. **Registry hygiene** — de-duplicate SIGP-001; decide the home of `SIGP-AVG-BET-FINDINGS-001`.
4. **SRL preflight generalization** — per §5 above.

None of these is a Phase 6 decision. None unblocks the hold.

---

## 7. What remains true from the original disposition

- The architecture is not disproven.
- The rulings whose substance survived the sweep stay preserved.
- No further H-4/H-5 freezing until the harness clears the fixture.
- The six audit §6 decisions stay deferred.

The hold stands. Only its diagnosis is corrected: less a missing layer than a skipped one.
