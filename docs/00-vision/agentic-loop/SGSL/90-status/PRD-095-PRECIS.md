# PRD-095 / EXEC-095 — Milestone Precis

**Software Governance Semantic Layer — Lane 1 v0 exemplar (e3)**
Closed 2026-09-01 · branch `feat/sgsl-e3-exemplar` · 17 files, +4,884/−27

---

## What it was

The first program to expose the organism graph's governance mechanics as a **callable, typed machine interface** rather than a CLI report. PRD-094 retrofitted a governance control plane onto the D3LT organism graph and proved it against one real fracture — the RS→Loyalty theo/accrual split-brain on edge `e3`. Lane 1 asks the next question: can that same governance substance be reached programmatically, by a caller that never runs `steward_report.py` as a script, without the access layer becoming a second reasoning tier of its own?

The thesis under test: *a semantic-mediation layer may expose, compose, normalize, type, and bound existing deterministic governance facts (ADR-066) — it may never choose, ratify, reinterpret, invent, promote, or mutate governance.*

## What shipped

|                         |                                                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| **Workstreams / gates** | 9 + Gate H9 + WS_EFFICACY = 11, four human acts (WS0 baseline, Gate H9 ratification, Gate H9 re-ratification, WS_EFFICACY acceptance) |
| **New package**         | `tools/organism-graph/sgsl/` — `contract.py` (typed result dataclasses), `service.py` (`query_governance`, `evaluate_seam`), `evidence.py` (`get_evidence`), `derivation.py` (`build_derivation_record`) |
| **New machine contract**| `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` — genuine Draft 2020-12 JSON Schema, ratified twice (original shape, then amended +4 fields)     |
| **Test suite**          | `test_sgsl_parity.py`, 946 lines, 11/11 checks (AC-1,2,3,5,6,7,8,9 + 2 DA-closure assertions + schema-instance validation)          |
| **Standing regression** | 11/11 parity · 12/12 golden · 7/7 steward-report · 2/2 validate-regression · 8/8 governance-binding · containment diff exit 0        |

## The outcome

Two live, callable operations — `query_governance(subject)` and `evaluate_seam(seam_id)` — plus `get_evidence(claim_type, claim_id)` now expose the **same** `e3` governance facts the Steward CLI already reported, field-by-field parity-proven against *both* pre-Lane-1 oracle rulings, not merely self-consistent with their own tests. `evaluate_seam`'s shipped type has no field capable of expressing a selected route — an observable-contract guarantee, not a call-graph promise: the judgment boundary holds because there is structurally nowhere to put a route selection, even by mistake.

A third, richer envelope — `SemanticMediationResult` / the `semantic_mediation` contract — is ratified as the target unified shape a future single caller should receive. It has **no live constructor**. That gap is not accidental scope-creep avoided by luck; it is the explicit, named boundary of this build, and closing it is already the subject of a separate, not-yet-started follow-up directive.

## Governance decisions that now stand

- **The ADR-066 judgment boundary held under adversarial review.** Neither `query_governance` nor `evaluate_seam` acquired selection authority; `required_sdlc_artifact` / `selected_route_reason` / `admissibility_decision` remain historical/source-only, echoed from an already-ratified ruling, never authored.
- **DEC-094-4's derivation posture — "direct read off the frozen edge, no query-catalog wrapper" — is now a typed, queryable fact** (`derivation_record`), not only a prose docstring. Both live operations return it, reusing data already in hand rather than paying for a second graph load.
- **Gate H9 was amended once, after its original ratification**, closing a real oracle-parity gap (`affected_organs`/`affected_edges`/`affected_meanings`/`implicated_invariants` — four facts PRD-095's own AC-1/AC-2 required but no typed field carried). The amendment reuses `steward_report.build_ruling`'s existing output verbatim; zero new mechanism.

## Defects the build caught in itself

Four, none found by the mechanical test suite passing — each found by checking the artifact against something *outside* the build rather than trusting its own self-report:

1. **`derivation_record` had zero call sites** (WS4 built the type; nothing wired it in) — FIB §6.4 was satisfied by the type system, not by the queryable interface. Found by a post-ratification Devil's Advocate pass.
2. **One governed-uncertainty branch was real, reachable, and untested** — `_promote_envelope_status`'s fallback (an escalation fired with no contested authority and no constraint error) had no fixture reaching it; the build's own `non_conformant` coverage only ever exercised a different branch.
3. **Docstrings overstated naming continuity** — 3 of 5 `get_evidence` claim-type namespaces (`finding`/`rule`/`control`) are new labels over differently-named existing fields (`site`/`decision_id`/`posture`); only 2 of 5 are pre-existing field names. The prose claimed all five were.
4. **The exemplar-oracle congruence check itself** — performed independently by reading both oracle files and both exemplars directly, not by trusting AC-1/AC-2's own test functions — found four facts with no typed home anywhere in the contract, despite the PRD's own AC-2 row listing them as an explicit obligation. WS8's own test for that AC never checked them.

## Where it stops

Hard, same posture as PRD-094. `POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` — drafted concurrently with this closure — names the FIB-anticipated next act: a thin assembler giving `SemanticMediationResult` a live constructor. It is explicitly **not** part of this build, not started, not authorized by this closure. Lane 2 (the coordination plane) is gated behind that assembler in turn — a Lane 2 that independently orchestrates `query_governance`/`evaluate_seam`/`get_evidence` itself, rather than consuming one assembled contract, is the exact failure mode the directive names and forbids.

---

`★ Insight ─────────────────────────────────────`
**Passing tests and matching ground truth are different claims, and this arc proved it twice.** WS8's own AC-1/AC-2 tests were thorough on everything they checked — and still missed four facts the PRD's own text required, because the test was written against the contract's self-consistency, not against the oracle files it was supposed to reproduce. The Devil's Advocate pass caught three more defects the same way: not by re-running the suite, but by asking whether a documented claim (a call site exists, a branch is tested, a name is pre-existing) was actually true. A test suite that only checks itself against itself has a blind spot exactly the size of what it forgot to assert.

**A structurally-absent field is a stronger judgment-boundary proof than a runtime check.** `evaluate_seam`'s type has no `selected_route`-shaped field at all — not a null one, not a validated-empty one. AC-8 doesn't need to prove the code never *chooses* to leave it empty; there's nowhere to put a choice even by accident. Compare `SemanticMediationResult`'s `admissibility_decision`, which *does* have a field and is kept honest instead by convention (HISTORICAL/SOURCE ONLY, never computed) — weaker in kind, which is exactly why it's the field still waiting on a live constructor and a judgment-firewall proof of its own.
`─────────────────────────────────────────────────`
