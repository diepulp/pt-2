---
arc: loyalty-accrual-architecture-discovery
phase: 6 (mid-gate integrity check)
date: 2026-09-18
status: assurance artifact (FIB §8.3: no human gate for the audit itself); §6 lists decisions only the human can make
trigger: the user flagged the "abandoned play" drift as an integrity risk and requested a scope-creep check plus a semantic-ambiguity sweep
---

# Semantic and Scope Integrity Audit (Phase 6, mid-gate)

## 0. Method

- **Artifact set:**
  - `00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md`
  - `40-deliverables/MIGRATION-BOUNDARY.md`
  - `40-deliverables/ADR-DISPOSITION-MATRIX.md`
  - `90-status/PHASE-6-RULINGS.md`
  - the five `docs/02-design/RFC-LOYALTY-ACCRUAL-*.md`
  - the `H-*-ratification-review.md` files
  - the defect note
- **Semantic pass:**
  - Frequency-scan 21 candidate terms (e.g. *settle* ×405, *close* ×124, *authorit* ×87, *measurement* ×83, *projection* ×65, *disposition* ×61).
  - For each, compare every meaning the arc gives it with how ratified canon outside the arc already uses it.
- **Scope pass:** classify every migration-boundary item and every successor act as one of:
  - **in-scope** (RatingSlip settlement, LoyaltyService accrual);
  - **accepted seam** (ruled);
  - **creep**, split by direction: upstream / sideways / downstream / ownership.
- Frozen ruling texts are not edited here. Where one is affected, §6 asks the human.

## 1. Self-audit error (corrected)

- **E-1.** The H-1 consequences, migration boundary item 16, the defect note and memory said "6 of 7 ledger writers are `SECURITY INVOKER`".
- **Live catalog:** there are **6 ledger inserters**, and **5** of them are INVOKER. `rpc_redeem_loyalty_locally` is DEFINER.
- **Cause:** the 7 *balance* writers (which include `rpc_reconcile_loyalty_balance`) were conflated with the ledger inserters. That is the same writer-of-a-table vs author-of-a-meaning error H-1 corrected in the RFC.
- **Status:** corrected in all four places, with an erratum note in the rulings consequence. The ledger keeps its historical row and adds an erratum row.

## 2. Scope creep: boundary crossings found

The containment rule (H-4.4) guards **upstream** only. The crossings below go **sideways**, **downstream**, or into **ownership**, and no rule guards them yet.

| Id | Direction | Where | Crossing | Suggested containment |
|---|---|---|---|---|
| SC-1 | **ownership** | RMC §3 A (`docs/00-vision/loyalty-canonization/40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md:78`); H-5 scope | A's D2 amendment says the *meaning* of `house_edge` / `decisions_per_hour` "passes to PM". But `game_settings` belongs to **CasinoService** (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:142`). PM owns only the pinned copy's use as a theo input. | H-5 must reconcile ADR-019 D2 **without** reassigning game-parameter meaning. Parameter meaning stays CasinoService's; PM owns the pinned copy. |
| SC-2 | **sideways** | Migration boundary item 9 vs "must not change" (ADR-044 entitlement boundary) | "One lock discipline on the projection row" binds **every** balance writer, including `rpc_redeem` and ADR-044's `rpc_redeem_loyalty_locally`. That is redemption and entitlement, outside §4.4 accrual, and it contradicts the boundary's own must-not-change line. | The accrual writer adopts the discipline. Other writers change only if conservation demonstrably requires it; otherwise their locking is an out-of-arc finding. |
| SC-3 | **sideways** | H-1 sole-author obligation; defect note | Closing the direct-insert path on an INVOKER-shared policy can force changes to all 5 INVOKER writers (redeem, promotion, manual credit, and so on). | Enforcement must leave the behaviour of non-`base_accrual` writers unchanged (a PRD entry check). |
| SC-4 | **ownership / sideways** | H-4 RFC item 5 (`docs/02-design/RFC-LOYALTY-ACCRUAL-POLICY-ITEMS.md:119`) | "Promotional use belongs to Path 2" gestures at promotion design. The multiplier column is CasinoService's. | The arc stops pinning the multiplier, and nothing more. The column and any promotion design are out-of-arc. |
| SC-5 | **downstream** | Boundary item 11 | Retiring the MEAS-001 comparand and `legacy_theo_cents` changes ADR-039 **measurement-layer** artifacts (another responsibility; S-12). | Record as a successor act of the measurement layer, not arc work. |
| SC-6 | **downstream** | Boundary items 10–11 | These re-point consumers in other contexts: the modal (RatingSlip BFF), Player 360 (`Player360DashboardService`), pit analytics, and the liability consumer. | **Downstream containment rule (proposed):** the arc changes only what it *publishes* (F1–F5). Consumer changes are limited to adapting to the new published shape (e.g. `0` → state) and must be enumerated. Redesigning or retiring another context's artifact is out-of-arc. |
| — | accepted seam | H-3 | Visit and PlayerService RPCs invoke PM settlement | none (ruled) |
| — | cross-program successor acts | H-6, H-1 | Wave-1 row 47 (financial standard); SRL lint (SRL infrastructure); SRM edits in several sections; graph label S-01 | Listed as successor acts; confirm none is performed inside this arc |

## 3. Semantic ambiguities: the "abandoned play" class

| Id | Sev | Term | Collision (evidence) | Effect |
|---|---|---|---|---|
| **SA-1** | **High** | **settled / settlement** | Financial canon reserves it for custody/reconciled authority: "no shift-end settlement values" (`docs/80-adrs/ADR-053-financial-system-scope-boundary.md:55`); "presents it as settled" is a named defect (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:29`); "settlement authority claims" need separate review (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:400`); "marker settlements" (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:719`). | The arc's central term labels an **`estimated`** value (H-6) as "settled". Rendered on a financial surface, "settled theo" + `estimated` reads as an authority upgrade (SRL Rule 5). It runs through H-1's admitted `settled_theo` / `settlement_state`, the settlement routine and F1. The SRL records are not authored yet, so a rename is still cheap. |
| **SA-2** | **High** | **abandoned** (after B1) | Frozen H-4.4 distinguishes "upstream command" from "operator ending play". But every settle path runs inside a staff-authenticated RPC with a staff actor (`docs/02-design/RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md:50`), so "operator" does not discriminate. "Upstream" is relative: in the arc's own topology PM is upstream of LA, so "upstream-forced" can read as "PM-forced". Move does not "end play". | The discriminator actually used is the **initiating context** (a RatingSlip command vs a Visit/PlayerService command), and today its only evidence is `settle_path`. B1's cause/state orthogonality holds for the sufficient-inputs case only. Suggested wording: *settlement initiated by a RatingSlipService command (close, move)* vs *by another context's command (rollover, exclusion)*. |
| **SA-3** | Med | **projection** | ADR-054 D4 "Consumers Are Projection-Only" (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:83`): a consumer-built read model. The arc uses it for (a) a writer-maintained stored copy that is also the lock target and redemption guard (balance projection), and (b) a computed display value (in-flight estimate). | Three meanings under one word. Liability, a financial consumer, reads it in the ADR-054 sense. H-1 classed `balance_projection` as `derived_surface_value`, "computed for display or API consumption" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:120`). But it is stored, locked and used as a guard: a **class misfit**. |
| **SA-4** | Med | **eligibility** | Five senses: ADR-014 visit classification (VisitService; `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:346`); the pinned `accrual_kind` (written at open from `visit_kind`); LA's decision (H-2, "Loyalty alone **determines**"); mid-session eligibility (`:434`); ADR-057 producer eligibility (`:1174`). | Under containment, LA **applies** a rule whose input classification is Visit's. "Determines" overclaims. |
| SA-5 | Low | **complete** | H-6 completeness (surface-contract `complete`) vs frozen H-4.4 "complete governed measurement inputs", in adjacent rulings | An SRL preflight would flag it. Use "sufficient". |
| SA-6 | Low | **correction** | Measurement correction (PM, H-2) vs ledger `adjustment`/`reversal` vs ADR-019 Path 4 "Manual Credits / Corrections", which also covers service-recovery `manual_reward` | Path 4's label merges fact kinds that H-1 separates |
| SA-7 | Low | **promotion** | ADR-019 Path 2 points overlay (reason `promotion`) vs `promo_program`/`promo_coupon` instruments (ADR-033) vs "promotional multiplier" | Feeds SC-4 |
| SA-8 | Low | **disposition** | H-3 `accrual_disposition` vs SRL's own `legacy_alias_disposition` record field vs this arc's adjudication "dispositions" vs the ADR disposition matrix | Inside SRL-LOY-001 the admitted term will sit beside SRL's own field name |
| SA-9 | Low | **policy** | `policy_snapshot.loyalty` holds game parameters (not policy); the `loyalty_policy` table (unread); valuation policy; "H-4 policy items"; RLS policy | Matters to H-5's D2 "namespace" wording |
| SA-10 | Known | **rated play record** | Still in terminal §0 item 2, §1 PM row, §2 settlement-state row | Carried to H-1 but never edited; waits for the SRL record |

## 4. Insight: the triggers that were missed

Each crossing and collision above came through one of six triggers. Each can be checked during design, before a proposal is written:

1. **A fix stated in another context's data** ("true end of play", "final bet on forced close") → upstream creep. *This is how "abandoned play" drifted.*
2. **"One X for all writers/consumers"** (one lock discipline, one estimate for every surface) → sideways and downstream creep (SC-2, SC-6).
3. **Reassigning the *meaning* of a value stored in another context's table** (`game_settings` → PM) → ownership creep (SC-1).
4. **Reusing a word another canon governs** ("settled", "projection", "eligibility", "complete") → the term imports that canon's obligations (SA-1, SA-3, SA-4, SA-5).
5. **Relative words used as definitions** ("upstream", "operator", "final") → a definition that shifts with the viewpoint (SA-2).
6. **Counts that merge categories** (writers of a table vs authors of a meaning) → wrong evidence (E-1, and the H-1 C-2 finding).

Proposed: add triggers 1–6 to the handoff's standing checks. Seed the loyalty SRL hard-fail list with SA-1…SA-5.

## 5. What is sound

- No frozen ruling crosses upstream beyond the H-3 seam.
- Ownership of settled theo (H-2), the SRL owner binding (H-1), and the `base_accrual` sole-author invariant do not depend on any finding above; only wording and scope clauses do.

## 6. Decisions for the human (not taken here)

> **DEFERRED under the Phase 6 INTEGRITY HOLD** (2026-09-18). These decisions are not put to the human until the upgraded harness passes `docs/00-vision/agentic-loop/SGSL/30-reference/LOYALTY-PHASE6-INTEGRITY-FIXTURE/`. The findings became that fixture's oracle.

1. **SA-1:** rename the `settle*` family before the SRL records are authored? This reopens H-1 *term naming* only, not ownership.
2. **SA-2:** re-word H-4.4's discriminator as *initiating context*, and replace "upstream" and "operator"?
3. **SC-6:** adopt the downstream containment rule next to the upstream one?
4. **SC-2 / SC-3:** limit the lock discipline and sole-author enforcement so non-accrual writers keep their behaviour?
5. **SC-1:** bind H-5 so game-parameter meaning stays CasinoService's?
6. **SA-3 / SA-4:** reclassify `balance_projection` and say "applies" instead of "determines" for eligibility (the latter touches H-2's frozen wording)?

Low items (SA-5…SA-10) can be handled at SRL record authoring through aliases and hard-fail phrases, unless the human rules otherwise.
