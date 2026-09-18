---
arc: loyalty-accrual-architecture-discovery
phase: 6
artifact: human rulings on TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13 (H-1…H-6)
status: IN PROGRESS — H-6, H-3, H-2 frozen; H-1, H-4, H-5 pending
---

# Phase 6 Rulings (record of human decisions)

Order of rulings, chosen by the human: H-6 first, then the open questions. H-3 follows H-6 because H-6 constrains it.

## H-6 — RATIFIED WITH CLARIFICATIONS (frozen 2026-09-18 by the human)

Provenance:
- Proposal: `docs/02-design/RFC-LOYALTY-ACCRUAL-FACT-CLASS.md`
- Independent check: `40-deliverables/expert-advisories/H6-FACT-CLASS-CHECK.md`
- Provisional ruling (two rounds): `90-status/H-6-ratification-provisional.md`
- Coordinator review: `90-status/H-6-ratification-review.md`

The human froze the revised text with both coordinator amendments (marked ⊕).

1. **Points and balance.** Accrued loyalty points and their balance are non-financial domain facts in a separate unit system.
2. **Liability.** Liability valuation remains an estimated financial valuation, ⊕ governed by ADR-039 Artifact 4 and Wave-1 §6.2/§6.3, outside Loyalty accrual.
3. **Settled theo.**
   - Settled theo is a monetary-valued derived measurement, rendered under the financial surface contract with authority `estimated`.
   - It is not an ADR-052 financial fact or authored financial event.
   - Wave-1 row 47 classifies rating-slip theo as Class B. That conflicts with ADR-052 and is over-broad. A successor governance act must formally correct that classification while preserving the `estimated` envelope semantics.
4. **No outbox.**
   - PM→LA consumption of settled theo is direct domain consumption, not ADR-054 event propagation.
   - Loyalty accrual therefore does not require `finance_outbox`.
   - If ADR-058 is later Accepted with wording that changes this classification, H-6(b) must be re-evaluated.
5. **Completeness.** Completeness derives from settlement state together with the governed measurement-gap posture established under H-4.6. `not_computable` and `abandoned` are never `complete`.
6. **H-3(c) excluded.**
   - Database-trigger accrual on settlement is excluded from the target.
   - Reason: the target places the accrual obligation explicitly in LA and requires server-side ownership to stay visible.
   - Supporting precedent: ADR-039's rejection of a close trigger, and ADR-054 D6's stance against hidden propagation.
   - ⊕ This ground depends on ratifying the target's explicit LA-owned obligation (shared core §2 element 5 / control 8, which holds under either A or B). If the target is returned, the exclusion rests on ADR-039 alone.
   - Reopening the option requires a separate human ruling.
7. **Migration boundary.** The four RFC §5 additions are accepted, subject to these clarifications.

**Governing distinction H-6 establishes:** envelope authority (`estimated` as a surface label) ≠ ADR-052 class membership.

**Successor acts created (outside the arc, FIB §17):**
- (i) Formally amend Wave-1 row 47: theo keeps `estimated` envelope semantics and is removed from Class B membership.
- (ii) Re-evaluate H-6(b) if ADR-058 is Accepted.
- (iii) Send the liability envelope gap (`services/measurement/dtos.ts:131-138`) to the financial-surface backlog.

## H-3 — RATIFIED WITH CLARIFICATIONS (frozen 2026-09-18 by the human)

Provenance: proposal `docs/02-design/RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md` · provisional ruling `90-status/H-3-ratification-provisional.md` · coordinator review `90-status/H-3-ratification-review.md` (all corrections accepted; both amendments adopted by the human in the frozen text).

> **H-3 — RATIFIED WITH CLARIFICATIONS.** Accrual is invoked synchronously inside the settlement transaction through the one shared settlement routine. Settlement guarantees invocation of the Loyalty boundary before commit; Loyalty owns the accrual obligation and resulting disposition. The PM→LA call is an explicitly accepted command-level cross-context write. The enclosing command actor from app.actor_id is the execution actor, with settle_path preserving whether the cause was close, move, rollover, or exclusion. Accrual is domain-precondition total; broken invariants and infrastructure failures fail closed and roll back settlement. Existing ledger-plus-projection idempotency is retained. Browser accrual hooks and the client-callable accrual RPC are retired. The owed set is an invariant assertion, not a queue. Loyalty disposition is derived, not stored: accrued (including zero points), ineligible, or not_computable; an abandoned settlement resolves according to H-4.4. Pre-target records are not retro-minted unless H-4.11 authorizes it.

Recorded consequences:
- **§8.3(4) act taken by the human.** S-09 is discharged: the command-level cross-context write is accepted, contained to one invocation site. It stands on this ruling, not on ADR-049's *Proposed* status.
- **TARGET §11 risk 2 changes:** there is no default retro-mint.
- **Successor act:** the SRM records command ownership ("settlement guarantees invocation; Loyalty owns the obligation").
- **RFC §8 open questions become successor-PRD entry checks,** not Phase 6 decisions:
  - closing roles vs the minting role gate;
  - the actor on rollover;
  - owed-assertion exposure (CI vs admin);
  - move's new-slip pin.

## H-2 — RATIFIED WITH CLARIFICATIONS (frozen 2026-09-18 by the human)

Provenance: proposal `docs/02-design/RFC-LOYALTY-ACCRUAL-THEO-OWNER.md` (first gate designed with plpgsql_check) · provisional ruling `90-status/H-2-ratification-provisional.md` · coordinator review `90-status/H-2-ratification-review.md` (5 clauses accepted, none refuted; amendments A1 and A2 adopted by the human).

> **H-2 — RATIFIED WITH CLARIFICATIONS.** Candidate A is ratified. Play Measurement owns settled theo; PM establishes it once under the unified settlement discipline and publishes it as `rating_slip.theo` under the governed `estimated` envelope. Loyalty does not own or re-derive the measurement. PM's measurement responsibility is independent of `accrual_kind`: PM attempts to establish settled theo for every rating-slip record, whether its visit is rated or ADR-014 unrated (compliance-only), according to the governed settlement-state rules; Loyalty alone determines accrual eligibility. LA consumes settled theo and settlement state and never evaluates theo, whether from raw play inputs or from the frozen settled record. Any future correction of the measurement remains PM-owned; Loyalty correction/reversal consumes the governed measurement fact authorized under H-4.9. Ratifying A commits H-5 to reconciling ADR-019 Path 1 and D2 with this ownership model; H-5 determines the form. B is rejected: with H-3 it gains no settlement-timing advantage; it would displace the Wave-1 `rating_slip.theo` label whose `estimated` envelope H-6 ratified; and repository code paths show settled theo serving compliance-only/analytics use independently of Loyalty accrual, so B either transfers non-Loyalty measurement into LA or preserves multiple producers.

Recorded consequences:
- **Correction ownership (recorded reading).** The owner is fixed now. Whether a measurement correction exists, and its form, stay with H-4.9. A settled record is never edited under any reading (TARGET control 1).
- **H-5 scope narrowed.** Reconciling ADR-019 Path 1 and D2 is no longer optional; only its form is open. ADR-039 D1 §5 (H-5(b)) is not bound by H-2.
- **Carried to H-1 (vocabulary):**
  - *rating-slip record*: PM's measurement unit;
  - *rated play*: ADR-014's classification for identified, Loyalty-feeding play;
  - the two are not synonyms.
  - The terminal still says "rated play record" (§0 item 2, §1 PM row, §2 settlement state); H-1 corrects it.
- **Evidence caveat.** The compliance-only ground rests on code paths. The local DB has 0 `compliance_only` slips, and production was not observed.

## H-1, H-4, H-5 — pending.
