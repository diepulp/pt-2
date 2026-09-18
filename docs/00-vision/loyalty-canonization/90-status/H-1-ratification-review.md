# H-1 — Coordinator Review of the Provisional Ruling

**Reviews:** `H-1-ratification-provisional.md` against `docs/02-design/RFC-LOYALTY-ACCRUAL-SEMANTIC-OWNERS.md` §7 and the repo (live catalog on local `supabase_db_pt-2`, same provenance as the H-2 RFC §2).
**Verdict:** decisions 1 and 3 ratified with no correction. **All four corrections SUBSTANTIATED; none refuted.**
- Correction 3 is **stronger than stated**: the repo shows a second path able to *author* `base_accrual`, not just a mixed writer list.
- Corrections 2, 4 and 5 are accepted, with an amendment each: express them through the SRL's **existing** record fields instead of new keys, and give the deferred gap inventory a home.

## C-1 — `telemetry_fact` must not negate semantic ownership: SUBSTANTIATED

- **The two concepts already have separate fields in the SRL.** The record shape carries `owning_context` and `authority_posture` as distinct fields (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:214`), so the distinction is structural, not just prose.
- **The TIA precedent is the exact case.** `telemetry_derived_drop_estimate_cents` is a **canonical** `telemetry_fact` owned by TableContextService, with `authority_posture: non_custody_estimate # … not an authoritative financial count` (`docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml:335-360`). In the SRL's own usage, "non-authoritative" in the class definition means *financial* authority.
- **Amendment A1:** record the clarification in the text *and* bind it to the fields: `owning_context: RatingSlipService`; `authority_posture: estimated` (the H-6 envelope value).

## C-2 — the ledger writer row conflates `loyalty_ledger` with `accrued_points`: SUBSTANTIATED, and worse

**Writer → reason (live bodies):**

| Writer | Reason written |
|---|---|
| `rpc_accrue_on_close` | `base_accrual` |
| `rpc_apply_promotion` | `promotion` |
| `rpc_manual_credit` | `manual_reward` |
| `rpc_redeem` | `redeem` |
| `rpc_redeem_loyalty_locally` | `redemption` |
| `rpc_issue_mid_session_reward` | **caller-chosen** |

Only one writer authors the TARGET §5 meaning (`base_accrual`, points from settled theo). The RFC's "accrued_points: 6 inserters" row was wrong in exactly the way the correction says.

**Second-author path (new).** `rpc_issue_mid_session_reward` takes `p_reason loyalty_reason` with no restriction on its value. It inserts `COALESCE(p_reason, 'manual_reward')` against any `open`/`paused` slip. It is granted to `authenticated`. Anchors: `supabase/migrations/20260304172335_prd043_d1_remove_p_casino_id.sql:738`, `:767-777`, `:808`, `:826`.

A direct call with `p_reason = 'base_accrual'` therefore writes an accrued-points row with caller-supplied points. At close, the unique key `(casino_id, rating_slip_id) WHERE reason = 'base_accrual'` (live index `ux_loyalty_ledger_base_accrual`) turns the real accrual into an idempotent no-op.

- The TS layer does not guard this. `MidSessionRewardReason` is `'mid_session' | 'session_end' | 'manual_adjustment'` (`services/loyalty/dtos.ts:316-319`), and none of those three is a `loyalty_reason` enum value. The in-app path is out of step with the database, and the database accepts `base_accrual` from any direct caller.
- *Caveat:* this comes from static reading of the live bodies. It was not executed.

**Amendment A2 (replaces the ruling's last SRM-gap sentence):**

> *accrued_points* means `loyalty_ledger` rows of reason `base_accrual`, authored solely by LoyaltyService's accrual function. Promotion, manual reward, redemption, adjustment and reversal are other ledger fact kinds and are not accrued points. `rpc_issue_mid_session_reward` can currently author `base_accrual` through its caller-supplied reason. That is a registered second-author gap that blocks PRD entry; the RPC's fate is H-4.10.

The enforcement hook becomes **once-per-record key + sole-author restriction on `base_accrual`**. The key alone already exists, twice (CD-36), and did not prevent this.

*Out-of-scope observation (for the later loyalty SRL, not H-1):* the enum carries both `redeem` and `redemption` for what reads as one meaning.

## C-3 — `accrual_disposition` must stay derived: SUBSTANTIATED (amendment on mechanism)

- **The risk is real.** A canonical `lifecycle_state` invites a stored column. H-3 ruled "derived, not stored" (`PHASE-6-RULINGS.md`, H-3).
- **Mechanism:** the SRL has no `derivation_only` key, and adding one changes the record shape (an SRL amendment in its own right). The native form already exists. TIA's `drop_estimate_state` is a derived `lifecycle_state` with `may_be_authored_by: none` and `may_be_derived_by: <owner>` (`docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml:227-255`).
- **Amendment A3:**
  - `may_be_authored_by: none`;
  - `how_the_system_knows`: derived from ledger row presence ∧ `settlement_state` ∧ eligibility;
  - an enforcement hook asserting that no column or table persists the disposition;
  - "owed" is never a disposition value (it remains the H-3 assertion).

## C-4 — records wait for H-4 as well as H-5: SUBSTANTIATED

These admitted meanings depend on H-4 items still open:
- `historical_theo` (H-4.8);
- `loyalty_terms` (H-4.1 rounding, H-4.5 multiplier);
- `settlement_state` `abandoned` and the disposition of abandoned play (H-4.4);
- identifier units (H-4.3);
- the ledger author inventory itself (H-4.10, per C-2).

The RFC already flagged two of these in its §8. Authoring after H-5 alone would force an early amendment.

**Amendment A4:** until the records exist, the H-1 owner/term structure lives in `PHASE-6-RULINGS.md`, and the SRM gap inventory lives in `MIGRATION-BOUNDARY.md`, so neither depends on a record that doesn't exist yet.

## Proposed frozen text (A1–A4 applied; changes in bold)

> **H-1 — RATIFIED WITH CLARIFICATIONS.** *Owner binding.* SRL ownership is bound to existing SRM services, not the arc's PM/LA/LD/PR analytical responsibilities. RatingSlipService owns settled theo, in-flight theo estimate and settlement state. LoyaltyService owns loyalty terms, accrued and suggested points, derived accrual disposition, loyalty balance and balance projection. *Settled theo class.* `settled_theo` is admitted as `telemetry_fact`. RatingSlipService remains the semantic authority for this meaning; `telemetry_fact` expresses its non-authoritative financial posture as an estimated operational measurement and does not negate canonical semantic ownership **(record fields: `owning_context: RatingSlipService`, `authority_posture: estimated`)**. *Vocabulary.* Admit positive terms only. Do not admit theo_posture or play_measurement as new canonical terms. rated_play remains governed by ADR-014/VisitService. Ambiguous legacy forms are handled through aliases and hard-fail phrases. *Accrual disposition.* Admit `accrual_disposition` as a derived LoyaltyService lifecycle meaning; no stored disposition fact is introduced **(`may_be_authored_by: none`; enforcement asserts no persisted disposition; "owed" is never a disposition value)**. *Packaging.* Use two owner-specific extensions, SRL-RS-001 and SRL-LOY-001. H-1 fixes their intended owner/term structure; the successor records are authored only after the remaining H-4 policy decisions and H-5 ADR reconciliation provide their final semantic/ADR basis **(until then the structure is held in PHASE-6-RULINGS and the gap inventory in the migration boundary)**. *SRM gaps.* Current writer mismatches are registered as target-to-current gaps and block PRD entry until reconciled. **`accrued_points` means `loyalty_ledger` rows of reason `base_accrual` authored solely by LoyaltyService's accrual function; promotion, manual reward, redemption, adjustment and reversal are other ledger fact kinds. `rpc_issue_mid_session_reward` can currently author `base_accrual` via its caller-supplied reason — a registered second-author gap blocking PRD entry (fate: H-4.10). The `accrued_points` enforcement hook is the once-per-record key plus a sole-author restriction.** *SRM clarification.* "RatingSlip stores telemetry only" is clarified, not reversed: settled theo is a RatingSlip-owned telemetry fact carrying the estimated financial envelope.

---

## Round 2 — review of the human's second-round text (provisional file rewritten 14:53)

The second round accepts A1–A4 and makes three refinements. **R1 and R3 are ACCEPTED. R2's intent is ACCEPTED, but one qualifier is REFUTED as a narrowing of H-3.** A new repo finding widens the C-2 gap.

| # | Refinement | Verdict |
|---|---|---|
| R1 | A2: freeze the sole-author **obligation**, and leave the mechanism to the successor PRD | **ACCEPTED, and strengthened by N-1.** The mechanism space spans RPC input, RLS, grants, enum tightening and H-4.10 retirement. Naming "a restriction" would pre-empt H-4.10 and would miss N-1. |
| R2 | "No **authoritative** persisted representation of `accrual_disposition` may exist"; API/view exposure allowed | **Intent ACCEPTED; the qualifier "authoritative" REFUTED.** H-3's frozen text is absolute: "derived, not stored" (`PHASE-6-RULINGS.md` H-3). "No *authoritative* persisted representation" permits a *non-authoritative* stored copy. That is how `player_loyalty.current_balance` began: a cache that grew 7 writers and 3 reconciliation surfaces (CD-18…20), which CR-01 lists as the anti-pattern "cache promoted to authority". Proposed wording: *no persisted representation; derived exposure through a DTO, API or non-materialized view is permitted; the successor PRD chooses the check.* |
| R3 | `accrued_points` = the original settled-play `base_accrual` fact, not the effective position after corrections. Adjustments and reversals are not alternate authors | **ACCEPTED.** It matches TARGET §5 (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:78`). The effective position is `loyalty_balance`. Append-only is live for sessions under RLS: the `loyalty_ledger_deny_update` / `_deny_delete` policies are `false`. *Historical caveat (not a text change):* one migration deleted and re-minted ledger rows (`supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:92`), so "immutable" is a target property. Pre-target rows fall under H-4.8. |

### N-1 (new, Class B): direct table INSERT is a third `base_accrual` authoring path

- The live policy `loyalty_ledger_insert` (`supabase/migrations/20260129193824_auth_hardening_write_rls_tightening.sql:131-132`) lets any `pit_boss`/`cashier`/`admin` session insert into `loyalty_ledger` directly through PostgREST. It checks only the casino and the role. **There is no restriction on `reason` or `points_delta`, and no balance update.**
- `authenticated` holds INSERT on the table.
- A direct insert with `reason = 'base_accrual'` both pre-empts the close-time accrual (the unique key makes it a no-op) and bypasses the balance projection (conservation break).
- Same caveat as C-2: this is from static reading of the live catalog; it was not executed.
- **Consequence for the frozen text:** the gap clause must name *both* paths. Otherwise H-1 registers half the gap and a PRD could close the RPC hole while leaving the table open.

### Does the second round answer the open questions?

- **Freeze text:** yes. A1–A4 are accepted, with the A2 substitution.
- **Handling the live defect:** partly. The ruling places it in the migration boundary and blocks PRD entry. It is silent on a visible backlog note and on a verification probe. Recording it in the migration boundary is taken as the answer, unless the human says otherwise.
- **Not covered by the second round:** R2 wording (above) and N-1 (above).

### Proposed frozen text, round 2 (the human's text; bold = R2 wording and N-1)

> **H-1 — RATIFIED WITH CLARIFICATIONS.** *Owner binding.* SRL ownership is bound to existing SRM services, not the arc's PM/LA/LD/PR analytical responsibilities. RatingSlipService owns settled theo, in-flight theo estimate and settlement state. LoyaltyService owns loyalty terms, accrued and suggested points, derived accrual disposition, loyalty balance and balance projection. *Settled theo class.* `settled_theo` is admitted as `telemetry_fact`. RatingSlipService remains the semantic authority for this meaning; `telemetry_fact` expresses its non-authoritative financial posture as an estimated operational measurement and does not negate canonical semantic ownership (record fields: `owning_context: RatingSlipService`, `authority_posture: estimated`). *Vocabulary.* Admit positive terms only. Do not admit theo_posture or play_measurement as new canonical terms. rated_play remains governed by ADR-014/VisitService. Ambiguous legacy forms are handled through aliases and hard-fail phrases. *Accrual disposition.* Admit `accrual_disposition` as a derived LoyaltyService lifecycle meaning (`may_be_authored_by: none`; `may_be_derived_by: LoyaltyService`). **No persisted representation of it may exist; derived exposure through a DTO, API or non-materialized view is permitted; the successor PRD chooses the check.** "Owed" is never a disposition value. *Packaging.* Use two owner-specific extensions, SRL-RS-001 and SRL-LOY-001. H-1 fixes their intended owner/term structure; the successor records are authored only after the remaining H-4 policy decisions and H-5 ADR reconciliation provide their final semantic/ADR basis (until then the structure is held in PHASE-6-RULINGS and the gap inventory in the migration boundary). *SRM gaps.* Current writer mismatches are registered as target-to-current gaps and block PRD entry until reconciled. `accrued_points` means the immutable `loyalty_ledger` `base_accrual` fact produced from settled play and authored solely through LoyaltyService's canonical accrual boundary. Promotion, manual reward, redemption, adjustment and reversal are distinct ledger fact kinds. `rpc_issue_mid_session_reward` can currently author `base_accrual` through its caller-supplied reason, **and the `loyalty_ledger_insert` RLS policy permits direct table inserts of any reason by `pit_boss`/`cashier`/`admin` sessions; these are registered second-author gaps** blocking PRD entry, with that RPC's fate reserved to H-4.10. The semantic enforcement obligation is once-per-record uniqueness plus sole-author enforcement of `base_accrual`; the successor PRD determines the enforcement mechanism. *SRM clarification.* "RatingSlip stores telemetry only" is clarified, not reversed: settled theo is a RatingSlip-owned telemetry fact carrying the estimated financial envelope.
