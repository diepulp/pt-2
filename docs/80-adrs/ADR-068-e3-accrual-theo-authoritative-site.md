---
id: ADR-068
title: Ratified Authoritative Site for the Accrual Theo Basis (`e3`)
status: Proposed
date: 2026-09-16
owner: Human (FIB §15 — authority for a meaning is a constitutional-identity decision; ratified at gate H-2)
decision_scope: >
  Seam-level only: the ratified authoritative_site for `loyalty-accrual-theo-basis` on edge `e3`
  (meaning `meaning-accrual-basis`), the subordination rule every other theo evaluation on the
  accrual path must obey, and this decision's relation to ADR-039 D3. Neither deprecates nor
  endorses the wider Loyalty architecture.
authority:                  # ADR-065 §2 field set — deliberately empty until the human signs H-2
  meaning: meaning-accrual-basis
  authority_scope: loyalty-accrual-theo-basis
  authoritative_site: null
  authority_status: contested
  ratified_by: null
  effective_from: null
  superseded_by: null
related:
  - "ADR-039-measurement-layer.md (D3; Approval Condition 3)"
  - "ADR-065-observed-vs-ratified-authority-firewall.md"
  - "ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md"
  - "ADR-067-lane-2-coordination-boundary.md"
evidence_basis:
  - "docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/e3-sgsl-envelope-at-freeze.json (sha256 50ec7e5da8e150685341752779c905b96103267778bcd8279e554ef221ca84c8)"
  - "docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml"
  - "docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/E3-PRE-ADR-RECONNAISSANCE.md (H-1a)"
  - "docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/E3-BASELINE-FREEZE.md (H-1)"
  - "docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md §4, §5, §7"
analysis: docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/20-plans-briefs/H-2-AUTHORITY-CANDIDATE-ANALYSIS.md
drafted_under: docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/90-status/H-2-directive.md
---

# ADR-068: Ratified Authoritative Site for the Accrual Theo Basis (`e3`)

## Status

> **2026-09-17 — retained as non-ratified evidence of a superseded framing.** The `e3` dual-swim-lane experiment that
> would have ratified this ADR at gate H-2 was fail-closed before that decision was taken
> (`docs/00-vision/loyalty-canonization/90-status/E3-CLOSURE-RECORD.md`). Per the successor FIB §13 this draft
> "MUST NOT constrain the target architecture merely because its candidate analysis already exists." It is not
> withdrawn; it is not to be ratified in this form; it may be superseded, narrowed or re-derived by the
> Target Loyalty Accrual Architecture.

**Proposed — unratified.** Drafted by the Lead Architect under the H-2 directive, from the `split-brain-authority` candidate analysis. The **Recommendation** below is advice to the human. The **Decision** section is blank until the human signs gate **H-2**. Until then, `authority.authoritative_site` stays `null` and `authority_status` stays `contested`.

## Context

Theo on the RatingSlip → Loyalty seam `e3` is evaluated at two sites, and no decision says which one is the basis for accrual.

| Graph site label | Implementation referent (evidence anchor) | What it does |
|---|---|---|
| `rpc_close_rating_slip` | `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:114-124` | Evaluates theo at close and materializes it to `rating_slip.computed_theo_cents` |
| `mint_points_rpc` | `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276`, the body of `public.rpc_accrue_on_close` | Re-evaluates theo at mint time instead of consuming the materialized value |

The label `mint_points_rpc` is semantic identity chosen at ratification; no function by that name exists (HF-001). The anchor is the implementation referent.

Both sites call the same IMMUTABLE formula, `public.calculate_theo_from_snapshot`. The formula is single. The **value** is not: the two evaluations differ in precision (integer cents at close, full `numeric` at mint), in failure posture (close writes `0` for a missing or malformed snapshot, mint raises `LOYALTY_SNAPSHOT_MISSING`), and in time and transaction of evaluation. The observation that both sites exist is ratified (RCA, 2026-08-12). The authority over which value is the accrual basis is not (ADR-065).

The governed briefing (`semantic_mediation(e3)`, frozen at H-1) requires a human decision on three triggers:

- `contested_or_unratified_authority`
- `frozen_decision_conflict`: ADR-039 D3 (materialize theo at close) is `approved_conditional`, `implemented` at close and `bypassed` at accrual
- `ownership_or_semantics_unestablished`

The Steward's governance ruling selected `ADR` as the route and named no site.

## Decision Question

A complete decision answers exactly these, and nothing more:

1. **Owner.** Which site, existing or new, is the ratified `authoritative_site` for `loyalty-accrual-theo-basis`?
2. **Relation to ADR-039 D3.** Does the decision conform to D3 or supersede it, in whole or in part?
3. **Subordination rule.** How must every other theo evaluation on the accrual path relate to the owner? Stated generically: dispositions for specific surfaces beyond the two graph sites are sealed.
4. **Failure posture** (recon §6 item 2). Is the owner's behaviour on a missing or malformed snapshot part of this decision, or an implementation detail?

## Candidates

Summarized from the candidate analysis, which carries the full evidence by anchor.

### Candidate A — the close-time materialized value (`rating_slip.computed_theo_cents`, RatingSlipService)

- **Relation to D3:** conforms and extends D3's purpose, from measurement to also being the accrual basis. It inherits D3's conditional lifecycle.
- **Preserves:** `inv-one-theo-authority` control 1 on the accrual path by construction: one value, consumed, never re-evaluated.
- **Subordination:** the mint path consumes the owner's value and never re-evaluates theo.
- **Consequences:** the close-time `0` sentinel and the stale-slip `0` become accrual truth unless the decision says otherwise. Accrual inherits integer-cents precision. Closed slips predating `chk_closed_slip_has_theo` (`NOT VALID`) may carry NULL.
- **Risks:** accrual authority rests on a conditionally approved ADR, and on an immutability invariant that D3 states only in prose.

### Candidate B — the mint-time evaluation (`rpc_accrue_on_close`, recorded in `loyalty_ledger.metadata.calc.theo`, LoyaltyService)

- **Relation to D3:** partially supersedes D3's binding to accrual. Materialization may remain as a measurement value in a separate authority scope. Ending it would be a full supersession.
- **Preserves:** fail-loud posture, full precision, and a permanent append-only record.
- **Subordination:** the close-time value may not be presented as the accrual basis and must be reconciled against the minted value within a declared tolerance.
- **Consequences:** two evaluations persist by design, managed by scope partition and reconciliation. Loyalty re-derives a fact from RatingSlip's raw fields, against `e3`'s consumption direction.
- **Risks:** without a real and enforced scope partition, B re-ratifies the "persist both rather than unify" choice the RCA identifies as the disease's tell (RCA §4).

### Companion rule C — the shared formula

`calculate_theo_from_snapshot` is the only theo formula, and no site evaluates theo other than through it. On its own this settles nothing, because every documented divergence sits outside the formula. It combines with A or with B, and it is the natural home of the envelope's second required control: shared golden vectors across the TypeScript and SQL surfaces.

## Recommendation (Lead Architect — advice to the human, not a decision)

**Recommend Candidate A, with companion rule C, under three conditions.**

**Rationale.**

1. **Ownership follows the inputs.** Theo is a function of play facts (average bet, duration) and a policy snapshot pinned on the rating slip at start. All of them are RatingSlip-owned. Points policy (conversion rate, rounding) is already single-owned by the snapshot's loyalty block and applied by Loyalty (recon §4). A puts the theo value where its inputs live and leaves points where their policy is applied. The split falls on the bounded-context line: RatingSlip publishes theo, Loyalty converts it.
2. **It matches the edge as ratified.** `e3` records Loyalty consuming RatingSlip. B keeps Loyalty re-deriving a RatingSlip fact from raw fields, which SRL Rule 4 (no consumer re-derivation) would require an explicit derivation grant to permit.
3. **It removes the fork instead of scoping it.** A leaves one value on the accrual path. B keeps two evaluations and relies on a partition plus a reconciliation control to stop them diverging. That is the missing-control condition of RCA §5 unless the control is built and enforced.
4. **It is the cure the record already names.** The governance binding marks close `implemented` and accrual `bypassed` against D3. The RCA names the unconsumed materialization as the inflection (I-4) and lists "mint consumes the materialized value" first among the missing controls (RCA §4, §7.1).

**Conditions (each is a decision, not a mechanism):**

- **R1 — Unknown is not zero.** The authoritative value must be able to express "theo could not be determined" separately from "theo is zero", and the accrual path must not mint on an undetermined value. Close still succeeds either way, so the availability decision behind the close-time default (ADR-039 DA P1-2) is kept. This follows the envelope's own invariant `inv-durable-close-to-accrual-obligation`: *"a closed slip either produces its accrual or produces a visible failure — never a silent nothing."* It also answers Decision Question 4: **under A, the failure posture is part of the ownership decision.** The close RPC's own comment already flags that its `0` default "can mask data-quality issues" (`20260307114918:123-124`).
- **R2 — The theo basis is the owner's stored precision.** Accrual derives points from the value as the owner stores it (integer cents today), and does not re-evaluate to recover precision. The human should accept this explicitly: at rounding boundaries, points for an identical slip may differ by the precision gap from a full-precision re-evaluation. Already-minted ledger rows are append-only and unaffected.
- **R3 — Abandoned-slip theo is the owner's rule.** The owner's value for slips closed as stale or abandoned is accrual truth. If that value is a deliberate "no meaningful theo", R1 governs whether it is undetermined or zero. The ADR records the rule; it does not set business policy for abandoned play beyond this.

**What would change this recommendation to B:** a ruling that the theo basis must keep full `numeric` precision (rejecting R2), or that fixing the failure posture at close (R1) is unacceptable. Either one makes the mint's fail-loud, full-precision evaluation the better owner. That choice brings the scope-partition and reconciliation obligations described under Candidate B.

**Relation to ADR-039 under the recommendation:** **conforms to D3** and extends its purpose. It does not supersede anything. ADR-039 remains `approved_conditional`; Approval Condition 3 (SRM registration) is untouched by this ADR and is carried as a deferred obligation.

## Decision

*To be recorded by the human at H-2. Until then this section stays empty and the ADR is not binding.*

Form for the decision (fill every blank; strike what does not apply):

> The ratified `authoritative_site` for `loyalty-accrual-theo-basis` on `e3` is **______**.
> This decision **conforms to / partially supersedes / supersedes** ADR-039 D3.
> Subordination rule: **______**.
> Failure posture on a missing or malformed snapshot is **part of this decision (state it) / an implementation detail**.
> Conditions adopted: **R1 / R2 / R3 / C / other: ______**.
> Ratified by **______**, effective **______**.

On signature: set `status: Accepted` and fill the `authority` block (`authoritative_site`, `authority_status: ratified`, `ratified_by`, `effective_from`). Then the operator grants the Lane 2 gate with `--route ADR`, citing this file's path and blob SHA in `--rationale` (HF-003 workaround).

## Consequences

Architectural consequences of **ratifying any owner**:

- The contradiction mark on the Lane 2 case (`theo_computation_site`) is adjudicated in substance by this ADR. The case records only the route (HF-003), so this document is the decision of record.
- The organism graph keeps reporting `authority_status: contested` until the experiment's Phase 4 delta (FIB §17). That is expected and is not a failed ratification (HF-004).
- Every theo evaluation on the accrual path other than the owner's becomes either subordinate (it consumes the owner's value) or a violation, described as "bypasses current ratified authority".
- Theo computation surfaces other than the two graph sites are governed by the generic subordination rule; their specific dispositions are sealed.

Additional consequences **under the recommendation (A + C, R1–R3)**:

- RatingSlipService becomes the publisher of the accrual theo basis, and LoyaltyService its consumer. The accrual theo value becomes a cross-context published fact, bringing the SRM/SRL obligations deferred below.
- The accrual path's error surface changes: an undetermined theo becomes a visible, non-minting outcome instead of a silently computed one.
- The discrepancy between materialized and minted theo stops being a divergence to measure and becomes a conformance property to verify.

## Deferred Obligations (Phase 4 disposition review; not performed by this ADR)

| Obligation | Why deferred | Reference |
|---|---|---|
| SRM registration of the accrual theo basis ownership, together with ADR-039 Approval Condition 3 | No canonical-doc edits before the freeze; wider Loyalty canon convergence is ruled for Phase 4 | ledger, Loyalty ADR disposition (2026-09-15) |
| SRL admission of the theo basis term (ADR-backed semantic amendment) | Same | `SEMANTIC_RESPONSIBILITY_LAYER.md` §9.2 |
| Back-annotating ADR-039 (if the ratified decision supersedes D3 in any part) | Editing ADR-039's status line trips `validate_governance.py` C2.5 mid-experiment | GF-001 |
| Transcribing the `authority` block into the organism graph (`0.1.0 → 0.2.0`) | Graph mutation happens only at Phase 4, through a human-ratified delta | FIB §17; HF-004 |

## Non-Goals

- No implementation plan, workstreams, migrations, ordering, or mechanism: those belong to the execution lanes after FREEZE_SHA.
- No inventory of consumers or call sites beyond the reconnaissance, and no disposition for any specific computation surface other than the two graph sites (sealed).
- No decision on the durability of close-and-accrue as one obligation beyond R1's "never a silent nothing". How that obligation is carried is outside the owner decision.
- No widening past `e3`; the sibling hazards (e7, e10, e13, e17, e18) are not prerequisites.
- Does not deprecate or endorse the wider Loyalty architecture, and does not deprecate ADR-039.

## Changelog

- 2026-09-16: Proposed. Drafted by the Lead Architect under the H-2 directive from the authority-candidate analysis; awaiting human ratification at H-2.
