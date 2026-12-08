---
arc: loyalty-accrual-architecture-discovery
phase: 6
artifact: human rulings on TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13 (H-1…H-6)
status: INTEGRITY HOLD (2026-09-18) — H-6, H-3, H-2, H-1, H-4.4 + containment frozen and preserved; no further freezing until the harness passes the integrity fixture
---

# Phase 6 Rulings (record of human decisions)

> **INTEGRITY HOLD (2026-09-18, human directive `90-status/fail-hold-disposition-phase-6.md`).**
> - **Why:** the single-agent, local-evidence workflow cannot show that a locally coherent ruling is globally coherent with the application's semantic and service graph. The trigger was `SEMANTIC-AND-SCOPE-INTEGRITY-AUDIT.md`.
> - **What is kept:** the rulings below keep their substance.
> - **What stops:** no further H-4/H-5 governance is frozen, and the audit's §6 decisions are **not** put to the human.
> - **Resume condition:** the upgraded harness must rediscover the known defects from the pre-sweep artifacts. Oracle: `docs/00-vision/agentic-loop/SGSL/30-reference/LOYALTY-PHASE6-INTEGRITY-FIXTURE/`.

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

## H-1 — RATIFIED WITH CLARIFICATIONS (frozen 2026-09-18 by the human)

Provenance: proposal `docs/02-design/RFC-LOYALTY-ACCRUAL-SEMANTIC-OWNERS.md` · provisional ruling `90-status/H-1-ratification-provisional.md` (two rounds; the file holds the second) · coordinator review `90-status/H-1-ratification-review.md`. Round 1: 4 corrections substantiated, A1–A4 proposed. Round 2: R1 and R3 accepted; R2's "authoritative" qualifier refuted as a narrowing of H-3; N-1 found. The human froze the round-2 text.

> **H-1 — RATIFIED WITH CLARIFICATIONS.** *Owner binding.* SRL ownership is bound to existing SRM services, not the arc's PM/LA/LD/PR analytical responsibilities. RatingSlipService owns settled theo, in-flight theo estimate and settlement state. LoyaltyService owns loyalty terms, accrued and suggested points, derived accrual disposition, loyalty balance and balance projection. *Settled theo class.* `settled_theo` is admitted as `telemetry_fact`. RatingSlipService remains the semantic authority for this meaning; `telemetry_fact` expresses its non-authoritative financial posture as an estimated operational measurement and does not negate canonical semantic ownership (record fields: `owning_context: RatingSlipService`, `authority_posture: estimated`). *Vocabulary.* Admit positive terms only. Do not admit theo_posture or play_measurement as new canonical terms. rated_play remains governed by ADR-014/VisitService. Ambiguous legacy forms are handled through aliases and hard-fail phrases. *Accrual disposition.* Admit `accrual_disposition` as a derived LoyaltyService lifecycle meaning (`may_be_authored_by: none`; `may_be_derived_by: LoyaltyService`). No persisted representation of it may exist; derived exposure through a DTO, API or non-materialized view is permitted; the successor PRD chooses the check. "Owed" is never a disposition value. *Packaging.* Use two owner-specific extensions, SRL-RS-001 and SRL-LOY-001. H-1 fixes their intended owner/term structure; the successor records are authored only after the remaining H-4 policy decisions and H-5 ADR reconciliation provide their final semantic/ADR basis (until then the structure is held in PHASE-6-RULINGS and the gap inventory in the migration boundary). *SRM gaps.* Current writer mismatches are registered as target-to-current gaps and block PRD entry until reconciled. `accrued_points` means the immutable `loyalty_ledger` `base_accrual` fact produced from settled play and authored solely through LoyaltyService's canonical accrual boundary. Promotion, manual reward, redemption, adjustment and reversal are distinct ledger fact kinds. `rpc_issue_mid_session_reward` can currently author `base_accrual` through its caller-supplied reason, and the `loyalty_ledger_insert` RLS policy permits direct table inserts of any reason by `pit_boss`/`cashier`/`admin` sessions; these are registered second-author gaps blocking PRD entry, with that RPC's fate reserved to H-4.10. The semantic enforcement obligation is once-per-record uniqueness plus sole-author enforcement of `base_accrual`; the successor PRD determines the enforcement mechanism. *SRM clarification.* "RatingSlip stores telemetry only" is clarified, not reversed: settled theo is a RatingSlip-owned telemetry fact carrying the estimated financial envelope.

Recorded consequences:
- **Sequencing.** H-1 → H-4 → H-5 → SRL-RS-001 + SRL-LOY-001 (successor acts) → PRD. Until the records exist, this ruling holds the owner/term structure, and `MIGRATION-BOUNDARY.md` holds the gap inventory.
- **Evidence caveat.** Both second-author paths (C-2, N-1) come from static reading of the live catalog and were not executed. Out-of-arc visibility: `docs/issues/loyalty-ledger/ISSUE-LOYALTY-LEDGER-BASE-ACCRUAL-SECOND-AUTHOR.md` (OPEN, unrated).
- **Mechanism entanglement.** 5 of the 6 ledger-inserting RPCs are `SECURITY INVOKER` on the same insert policy (erratum 2026-09-18: first recorded as "6 of 7", which conflated the 7 balance writers with the 6 ledger inserters). Closing the hole is PRD scope, and it interacts with H-3's internal accrual function, H-4.9 and H-4.10.
- **Successor acts (FIB §17):**
  - SRM `:455` clarified;
  - `:1114` settled-theo writer list corrected (4 writers; exclusion omitted today);
  - mint and ledger writers registered (1 of 6 today);
  - `:462` column name corrected (`current_balance`);
  - loyalty hard-fail rules added to `scripts/semantic/srl_intake_lint.py`.
- **Record-authoring notes (carried to SRL-LOY-001):** `accrued_points` is the original settled-play fact, not the effective position after corrections. The effective position is `loyalty_balance`. "Owed" is an invariant violation, never a disposition value.

## H-4 — PARTIAL: item 4 and lifecycle containment frozen 2026-09-18 by the human

Provenance: proposal `docs/02-design/RFC-LOYALTY-ACCRUAL-POLICY-ITEMS.md` (§3.1 containment rule added after the human flagged drift into the Visit and rating-slip lifecycles) · provisional ruling `90-status/H-4-ratification-provisional.md` (covers containment and item 4 only) · coordinator review `90-status/H-4-ratification-review.md`. W-1…W-4 accepted, none refuted. Amendments B1 (`abandoned` vs `not_computable`) and B2 (boundary item 1 narrowed) adopted by the human.

> **H-4 item 4 — CONTAINED.** Under the current VisitService and PlayerService contracts, rollover- and exclusion-caused settlements do not provide the complete governed measurement inputs required to establish settled theo. They therefore resolve to `abandoned`, with no settled theo and no base accrual. `settle_path` records the cause of settlement but does not itself define settlement state. Both `abandoned` and `not_computable` mean that governed inputs are insufficient: `abandoned` when settlement was forced by an upstream command rather than an operator ending play, `not_computable` on an operator settlement; sufficient inputs yield `settled` on any path. This preserves today's effective no-theo/no-accrual outcome while removing the literal-zero sentinel. Whether these lifecycle paths should eventually provide sufficient inputs for measurement and accrual is deferred to a successor Visit/Exclusion lifecycle arc.
>
> **Lifecycle containment (standing; migration boundary "must not change").** Loyalty canonization may not alter VisitService or PlayerService rules governing when or why a rating slip terminates, stale-rollover triggering, visit/slip status transitions, exclusion enforcement, or upstream `end_time` semantics. Cross-context interaction is limited to the ratified H-3 seam: upstream commands invoke RatingSlipService settlement and provide the data and `settle_path` already available to them. Any proposed Loyalty/measurement rule requiring additional upstream state or changed upstream behaviour is an out-of-arc finding and requires a successor lifecycle decision. §3.1's test applies to every H-4 item and to H-5. Migration boundary item 1 is narrowed accordingly: bet and active duration freeze where the settling path supplies them.

Recorded consequences:
- **Settlement-state semantics (carried to SRL-RS-001).**
  - `settled`: sufficient governed inputs, on any path.
  - `abandoned`: insufficient inputs on an upstream-forced settlement; an expected outcome.
  - `not_computable`: insufficient inputs on an operator settlement; a defect signal.
  - `settle_path` is evidence of the cause, not a definition of the state.
- **Out-of-arc findings, deferred to a Visit/Exclusion lifecycle arc:**
  - lazy stale rollover (`end_time` = the player's return, not the end of play);
  - forced close freezes neither bet nor duration;
  - no distinct status for upstream-forced closes;
  - whether forced-exclusion play should earn.
- **H-5 is bound by the containment test** (W-4): ADR reconciliation may not change upstream lifecycle behaviour.

## H-4 items 1, 2, 3, 5, 6, 7, 8, 9, 10, 11 and H-5 — pending.
