# H-4 — Coordinator Review of the Provisional Ruling

**Reviews:** `H-4-ratification-provisional.md` against `docs/02-design/RFC-LOYALTY-ACCRUAL-POLICY-ITEMS.md` (§3.1, §4.4, §7) and the repo.
**Scope of the provisional ruling:** it rules on the **containment rule** and **item 4** only.
- Items 1–3 and 5–11 are described as *compatible with the rule*. That is a containment check, not a ratification of their proposals.
- Items 7 and 11 (business) are not answered.

H-4 therefore **cannot freeze whole** from this file. It can freeze **H-4.4 and the containment rule** now (§4 below).

**Verdict on the corrections:** all four ACCEPTED; none refuted. W-1 creates one new ambiguity, and one existing boundary item now contradicts the rule. Two amendments follow.

## W-1: `settle_path` is the cause, not the definition of `abandoned`: ACCEPTED, with amendment B1

- **Substantiated.** H-3 introduced `settle_path` to "preserve whether the cause was close, move, rollover, or exclusion" (`PHASE-6-RULINGS.md` H-3). That is cause, not state. The RFC's §4.4 rule, "`settle_path` ∈ {rollover, exclusion} publishes `abandoned`", coupled the state to the mechanism. The exclusion example in the ruling shows the harm: a future exclusion that hands over full inputs would still be forced into `abandoned`.
- **New ambiguity the correction creates.** The frozen wording defines `abandoned` as *"do not provide the complete governed measurement inputs required to establish settled theo"*. That is also the definition of `not_computable`: a missing precondition resolved at settlement (TARGET §4 step 3; RFC item 2, missing pin key → `not_computable`). The target lists the two as distinct values (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:43`), but with this wording nothing tells them apart. That is one meaning under two labels, the pattern CR-01 §4 watches for.
- **B1 (minimal):** both states mean *insufficient governed inputs*. They differ by **how play ended**, which PM receives at the seam:
  - `abandoned`: inputs are insufficient **and** settlement was forced by an upstream command, not an operator ending play. This is an *expected* outcome of upstream contracts.
  - `not_computable`: inputs are insufficient on an operator settlement. This is a *defect signal*; after item 2 it should be near-empty.
  - Sufficient inputs → `settled`, **whatever the path**. That meets the ruling's future-exclusion case.
  - `settle_path` is the evidence for "forced vs operator". It does not decide the state by itself.
- *Alternative, not recommended:* collapse `abandoned` into `not_computable`. That is simpler, but it loses the defect-vs-expected distinction, and H-3 and H-6 name `abandoned` explicitly.

## W-2: "today's behaviour" softened to "today's effective outcome": ACCEPTED

- **Substantiated.** There is no `abandoned` concept in code. The two paths write `status = 'closed'`, `computed_theo_cents = 0` (`supabase/migrations/20260310004409_player_exclusion_enforcement.sql:163-167`; `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:758-762`).
- The RFC §4.4 wording, "today's effective behaviour, now made explicit", overstated this. The ruling's phrasing is exact: *preserves today's effective outcome while replacing the zero sentinel.*

## W-3: freeze the containment rule strongly in the migration boundary: ACCEPTED, with amendment B2

- **Substantiated.** The proposed text names the legal seam, which "don't change VisitService" does not. It is consistent with H-3: the seam is an *invocation* that replaces the inline `computed_theo_cents = 0` write, and it does not alter when or why a slip terminates.
- **Existing contradiction (B2).** Migration boundary item 1 says **all four** settle paths "freeze the bet of record and the active duration" (`docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:15`). Rollover and exclusion cannot do that without upstream change. That is exactly what the rule forbids. Item 1 must read: *all four paths pass through the one settlement routine; it freezes bet and active duration **where the path supplies them**; otherwise the state is `abandoned` (B1).*
- **Not affected:**
  - "4 of 4 settle paths reach accrual" (TARGET §14) still holds. All four reach LA, and LA derives a non-accrued disposition for `abandoned` (H-3).
  - The SRM writer gap (H-1 §4.4) is unchanged. The seam still replaces the foreign column writes.

## W-4: §3.1 also bounds H-5: ACCEPTED (no text change)

- H-5 may reconcile ADR-019's ownership, formula and pin text. It may not resolve an ADR inconsistency by changing how VisitService or PlayerService close slips. H-5's RFC will state this test.

## Proposed frozen text: H-4.4 and the containment rule (B1 and B2 in bold)

> **H-4 item 4 — CONTAINED.** Under the current VisitService and PlayerService contracts, rollover- and exclusion-caused settlements do not provide the complete governed measurement inputs required to establish settled theo. They therefore resolve to `abandoned`, with no settled theo and no base accrual. `settle_path` records the cause of settlement but does not itself define settlement state. **Both `abandoned` and `not_computable` mean that governed inputs are insufficient: `abandoned` when settlement was forced by an upstream command rather than an operator ending play, `not_computable` on an operator settlement; sufficient inputs yield `settled` on any path.** This preserves today's effective no-theo/no-accrual outcome while removing the literal-zero sentinel. Whether these lifecycle paths should eventually provide sufficient inputs for measurement and accrual is deferred to a successor Visit/Exclusion lifecycle arc.
>
> **Lifecycle containment (standing; migration boundary "must not change").** Loyalty canonization may not alter VisitService or PlayerService rules governing when or why a rating slip terminates, stale-rollover triggering, visit/slip status transitions, exclusion enforcement, or upstream `end_time` semantics. Cross-context interaction is limited to the ratified H-3 seam: upstream commands invoke RatingSlipService settlement and provide the data and `settle_path` already available to them. Any proposed Loyalty/measurement rule requiring additional upstream state or changed upstream behaviour is an out-of-arc finding and requires a successor lifecycle decision. §3.1's test applies to every H-4 item and to H-5. **Migration boundary item 1 is narrowed accordingly: bet and active duration freeze where the settling path supplies them.**

**Still open in H-4:** items 1, 2, 3, 5, 6, 8, 9, 10 (constrained proposals awaiting ratification) and items 7 and 11 (business decisions).
