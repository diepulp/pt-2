---
arc: loyalty-accrual-architecture-discovery
phase: 6 (H-3)
artifact: coordinator review of `90-status/H-3-ratification-provisional.md`
date: 2026-09-18
status: assurance (FIB §8.2) — informs the human ruling, does not make it
---

# Review — H-3 Provisional Ratification

**Verdict:** all seven rulings and all five corrections are **accepted**. None is refuted. Two corrections are **substantiated against the repo** (ownership, idempotency). Two need small amendments so they don't pre-decide later questions:
- **Amendment 1:** "abandoned" as a Loyalty disposition would pre-decide H-4.4.
- **Amendment 2:** "disposition" must stay *derived*, or it invites a new stored-outcome table.

Both refine wording only. Neither changes the mechanism.

## Corrections

| Correction | Verdict | Evidence / reasoning |
|---|---|---|
| **Ownership.** Replace "Settlement owns the obligation to invoke accrual" with "Settlement guarantees invocation of the Loyalty accrual boundary…; Loyalty owns the accrual obligation and its outcome" | **ACCEPTED — the RFC was wrong** | The final document gives the obligation to LA ("the accrual obligation", `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:31`; "LA owns it on the server", `:69`). The RFC's sentence created a second owner of one obligation, the pattern this arc exists to remove. The corrected split is coherent: PM guarantees the handoff as a completion condition of settlement; LA owns eligibility, conversion, the ledger, the projection and the disposition. |
| **Cross-context write accepted explicitly** (discharges S-09) | **ACCEPTED** | Consistent with ADR-049's standing direction (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:176`) and its "new command-level cross-context write" naming (`:115`). Record in the ledger that the human, not the coordinator, took this §8.3(4) act, and that ADR-049 is itself *Proposed*. The acceptance therefore stands on this ruling, not on ADR-049's status. |
| **Actor = the command actor, not the historical operator of the play** | **ACCEPTED** | Verified: every settle RPC derives staff context. `rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit` (stale-slip close in STEP 6) and `rpc_create_player_exclusion` all call `set_rls_context_from_staff()` (local catalog query 2026-09-18). ADR-040 Category A is "who performed this operation" (`docs/80-adrs/ADR-040-identity-provenance-rule.md:57`). The rollover opener did perform the operation that caused settlement. `settle_path` carries the distinction. |
| **Totality narrowed** to "domain-precondition total"; broken invariants fail closed; ledger + projection idempotent *as a unit* | **ACCEPTED; the idempotency half is already live** | The narrowing is correct. "Cannot fail for any deterministic reason" overstated it: corrupt stored states must still abort. On idempotency, the live body already skips the projection on replay. `ON CONFLICT (casino_id, rating_slip_id) DO NOTHING` → `IF NOT FOUND` → return the existing entry *before* `UPDATE public.player_loyalty` (live `rpc_accrue_on_close` body, lines 114-143 vs 147; defined in `supabase/migrations/20260318131945_snapshot_rounding_policy.sql`). So this is a **property to preserve** through the refactor, not a new requirement. ADVICE: record it as "retain", so a later rewrite doesn't silently drop it. |
| **Outcome ≠ row;** invariant = "exactly one Loyalty disposition per terminal settlement; exactly one durable accrual fact per eligible settled record" | **ACCEPTED, with amendments 1 and 2** | It correctly stops "exactly one accrual outcome" being read as "every slip writes a row". It is also consistent with the final document's zero-point rule: an *eligible* record that earns 0 points still gets a row, so "owed" terminates (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:75`). ADVICE: say explicitly that eligible-with-zero-points is `accrued` (0), never "no row". |

## Amendments (proposed)

1. **"abandoned" is a settlement state, not yet a Loyalty disposition.** The provisional lists the dispositions as `accrued | ineligible | not_computable | abandoned`. Whether abandoned play earns is **H-4.4**, which is undecided. Listing `abandoned` as a no-row disposition assumes H-4.4 = "does not earn".
   - Wording: *dispositions are `accrued` (including 0 points) | `ineligible` | `not_computable`; an `abandoned` settlement resolves to one of these as H-4.4 rules.*
2. **Disposition is derived, not stored.** The final document already fixes "outcome derived, not stored" (`:69`, and review §2 element 5). Without that phrase, "every terminal settlement reaches exactly one Loyalty disposition" is untestable for no-row outcomes. It would also invite a stored disposition table, which is new machinery (FIB §11 Q9).
   - Wording: *the disposition is derived from settlement state + eligibility + presence of the accrual fact; no disposition record is added.*

## Consequences to record at freeze

- **TARGET §11 risk 2 changes.** Under (b), the "owed" query is an assertion, not a worker, so nothing retro-mints by default. The risk becomes "retro-accrual only if H-4.11 authorizes it".
- **Migration boundary items 6, 8 and 12** gain the H-3 specifics: one invocation site; actor + `settle_path`; retirement of `rpc_accrue_on_close` and the hooks; the SRM command-ownership record as a successor act.
- **RFC §8 open questions survive as PRD-entry checks, not Phase 6 decisions:** closing roles vs minting role gate; move's new-slip pin; admin view vs CI-only for the owed assertion.
