# SEMANTIC-MEDIATION-SCHEMA-v0 — Ratification Record (Gate H9)

**Gate:** GATE_H9, EXEC-095 (PRD-095 §2 item 4 / Appendix A item 5 / §8 DoD item 8)
**Date:** 2026-09-01
**Decided by:** Human (Vladimir Ivanov), via the `/build --resume` pipeline session for PRD-095
**Prepared by:** build-pipeline (WS7 assembled the candidate; WS8 proved parity + schema-instance validation; the pipeline prepared this review packet and adjudicated four framed questions, but did not and could not self-ratify — ADR-066 / this arc's boundary-firewall pattern reserves that act to a human)

## Decision

**GATE_H9: APPROVED.**

`SEMANTIC-MEDIATION-SCHEMA-v0.candidate.yaml` is ratified as the current authoritative SGSL Lane 1 v0 machine contract and is promoted byte-identically (no re-authoring — confirmed via `diff`, exit 0) to the canonical path:

```
docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml
```

Ratification confirms the contract shape, typed governance/authority semantics, evidence/provenance structure, the governed-uncertainty taxonomy, and the ADR-066 judgment boundary. It does not claim permanence; future changes require an explicit superseding governance act (the same re-freeze precedent `ADR-064` already established for the sibling `steward_ruling` schema — a new ADR, not a silent edit). The FIB itself (line 466) leaves open whether `semantic_mediation` should ever formally supersede or alias `steward_ruling` — this ratification does not resolve that question; it remains open.

## Implementation caveat (load-bearing — carry forward to the efficacy review)

**No live `SemanticMediationResult` constructor/assembler is currently wired into `tools/organism-graph/sgsl/service.py`.** Grep-confirmed: zero call sites construct `SemanticMediationResult` anywhere in the shipped package. The two canonical example instances (`examples/semantic-mediation-e3-contested.yaml`, `examples/semantic-mediation-e3-settled.yaml`) were assembled during WS7 via a one-off, uncommitted scratchpad script that combined `query_governance`/`evaluate_seam`/`build_derivation_record` output by hand — this was done to validate the contract shape and prove parity (both instances validate against the ratified schema with 0 `jsonschema.Draft202012Validator` errors, independently re-confirmed), not to demonstrate a production call path.

Therefore: **this ratification establishes the authoritative target contract, not evidence that the full `semantic_mediation` envelope is already served by a runtime API.** Any future constructor or adapter that emits this envelope must be validated against this ratified schema and against ADR-066's judgment boundary (in particular: `selected_route_reason` / `required_sdlc_artifact` / `admissibility_decision` remain historical/source-only, and `evaluate_seam`'s own result type must continue to carry none of them) before being treated as conformant.

**Consequence for the terminal efficacy review (WS_EFFICACY):** it should not conclude Lane 1 is "fully exposed" via a unified callable contract. It can truthfully conclude that the semantic primitives (`query_governance`, `evaluate_seam`, `get_evidence`) are exposed and parity-proven, and that the unified `semantic_mediation` machine contract is now ratified — but whether the unified envelope itself is directly callable in production remains an explicit follow-on wiring concern, out of scope for this v0 build (no PRD-095 DoD item requires a live constructor; DoD items 1–10 were checked against this PRD's actual text before writing this note).

## Evidence reviewed at this gate

- Candidate schema: well-formed Draft 2020-12 JSON Schema (`jsonschema.Draft202012Validator.check_schema` passed, independently re-run).
- Both example instances validate against the candidate schema with 0 errors (independently re-run, not only WS8's self-report).
- `control_coverage` (top-level `/properties/control_coverage`) and `authority_site_facts` (nested `$defs/authority_state/properties/authority_site_facts`) confirmed structurally separate via direct key-path search — never merged.
- `EvaluateSeamResult`'s field set contains no `selected_route`/`selected_route_reason`-shaped field (WS8 AC-8, independently re-confirmed via `test_sgsl_parity.py`'s GREEN re-run).
- Full 9-workstream build (WS0–WS8) containment-verified: zero drift across the five core `tools/organism-graph/` modules plus `requirements.txt` (containment-baseline vs. containment-comparison, `diff` exit 0).
- All 5 test-pass gate scripts (`test_sgsl_parity.py`, `run_golden.py`, `test_steward_report.py`, `test_validate_regression.py`, `test_governance_binding.py`) exit 0, independently re-run.

## Next step

Proceed to WS_EFFICACY (PRD-095 §8 DoD items 9–10) — the terminal human efficacy review, carrying this ratification record's caveat forward so the review does not overclaim runtime exposure beyond what this v0 build actually shipped.

## Addendum (2026-09-01, post-ratification) — DA Finding A remediated

A post-H9 Devil's Advocate review over the shipped code (not this schema — see scope note below) found a **separate** gap from the "Implementation caveat" above: `build_derivation_record` (WS4) had zero call sites anywhere in `sgsl/service.py`. `QueryGovernanceResult` and `EvaluateSeamResult` — the two operations that ARE live and callable today — populated only the older `DerivationProvenance` block, which has no field for the deterministic derivation-rule identifier (DEC-094-4) FIB §6.4 requires. FIB §6.4 was satisfied by the type system (the `DerivationRecord` type existed) but not by the queryable interface — the same class of gap as the caveat above, but on the two operations that actually run, not on the unconstructed `SemanticMediationResult`.

**This addendum does NOT reopen GATE_H9.** Confirmed before making any change: the ratified `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` governs `SemanticMediationResult`'s shape only. `QueryGovernanceResult`/`EvaluateSeamResult` were never schema-ratified — plain dataclasses, no frozen JSON-Schema contract, no H9 constraint on them. Adding a `derivation_record` field to both is a pure addition to an un-ratified internal contract, not a revision of the ratified one.

**Fix applied:** both dataclasses gained a `derivation_record: DerivationRecord | None = None` field (same type, same field name `SemanticMediationResult` already uses — no new vocabulary). `query_governance`'s and `evaluate_seam`'s success paths now call `build_derivation_record(...)`, each reusing the graph/ruling data already in hand rather than paying for a second `load_graph()` call. A new gate assertion (`test_sgsl_parity.py`'s `DA-A` check) proves both live operations return a non-null `derivation_record` with `derivation_rule_id == "DEC-094-4"` against real e3 data. All 5 test-pass gate scripts plus containment-comparison re-run GREEN after the fix, with zero drift on the frozen `tools/organism-graph/` core modules.

The "Implementation caveat" section above is unchanged and still true: `SemanticMediationResult` itself still has no live constructor. This addendum closes a narrower, distinct gap on the two operations that are actually callable.

## Addendum 2 (2026-09-01) — RE-RATIFICATION: 4 fields added (efficacy-review gap)

**Gate:** GATE_H9, re-ratification. **Decided by:** Human (Vladimir Ivanov), same `/build --resume` session. **Trigger:** the human efficacy review (WS_EFFICACY prep), performed independently against both pre-Lane-1 steward_ruling oracles rather than trusting the mechanical tests' self-report, found `affected_organs`, `affected_edges`, `affected_meanings`, and `implicated_invariants` — facts PRD-095's own AC-1/AC-2 rows explicitly require — had no typed field anywhere in the ratified contract, and WS8's own AC-1/AC-2 tests never checked them despite the PRD text. User classified this P1/efficacy-blocking and directed: add typed fields, extend WS8, rerun gates, re-ratify.

**Decision: APPROVED.** `SEMANTIC-MEDIATION-SCHEMA-v0.candidate.yaml` (amended) is promoted byte-identically to the canonical path, superseding the original Gate H9 shape (diff confirmed exit 0 after promotion).

**What changed:** 4 new required properties (`affected_organs: string[]`, `affected_edges: object[]` via new `$defs/affected_edge`, `affected_meanings: object[]` via new `$defs/affected_meaning`, `implicated_invariants: string[]`) added to the schema and to `sgsl.contract.QueryGovernanceResult`/`SemanticMediationResult`. `query_governance`'s success path now populates them from `ruling.get(...)` — the `ruling` dict (`steward_report.build_ruling`) already computed all four facts; this is a pure expose, zero new mechanism (ADR-066 conformant). `evaluate_seam`/`EvaluateSeamResult` are untouched — seam-scoped by design, never claimed these subject-level facts.

**`implicated_invariants` namespace note:** this is the constitutional-graph fracture-violates invariant set (`inv-01`, `inv-09`-style IDs), a DIFFERENT namespace from `control_coverage[]`'s own named invariants (`inv-one-theo-authority`, etc.) — never a substitute for it.

**Evidence independently re-verified:** both oracle files (`steward-ruling-loyalty-accrual-governance-v0.yaml`, `-final-v0.yaml`) read directly and compared field-by-field against the live `query_governance()` output and both amended example instances — `affected_organs: [rating-slip-service, loyalty-service]`, `affected_edges: [{id: e3, ...}]`, `affected_meanings: [{id: meaning-accrual-basis, ...}]`, `implicated_invariants: [inv-01, inv-09]` all match verbatim. All 6 gates re-run GREEN after the amendment: 11/11 `test_sgsl_parity.py` (AC-1/AC-2 now assert all 4 new facts against both oracles), 12/12 `run_golden.py`, 7/7 `test_steward_report.py`, 2/2 `test_validate_regression.py`, 8/8 `test_governance_binding.py`, containment-comparison diff exit 0 (zero drift on the frozen baseline modules throughout).

**Both prior caveats remain true and unchanged:** `SemanticMediationResult` still has no live constructor (Implementation caveat, above); Finding A's `derivation_record` wiring (Addendum 1) is unaffected by this amendment.

**Next step:** proceed to close WS_EFFICACY on this now-amended, re-ratified contract.
