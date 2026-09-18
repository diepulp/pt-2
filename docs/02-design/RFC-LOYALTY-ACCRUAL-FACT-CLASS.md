---
id: RFC-LOYALTY-ACCRUAL-FACT-CLASS
title: "Design Brief: Loyalty Accrual Fact Class and Propagation Boundary (Phase 6 gate H-6)"
owner: coordinator (Loyalty Accrual Architecture Discovery arc)
status: Accepted — H-6 ruled 2026-09-18 (RATIFIED WITH CLARIFICATIONS; see docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
date: 2026-09-18
affects:
  - LoyaltyService (accrual, ledger, balance projection)
  - RatingSlipService (settlement, settled theo)
  - MeasurementService (liability consumer)
  - ADR-054 (D6 scope, if H-3 option c is pursued)
  - ADR-058 (classification record, Proposed)
gate: H-6 of docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13
---

# Design Brief / RFC: Loyalty Accrual Fact Class and Propagation Boundary

> Purpose: propose direction and alternatives with tradeoffs before the Phase 6 ruling, and before any PRD.
> Structure: funnel style (context -> scope -> overview -> details -> cross-cutting -> alternatives).
> This RFC decides nothing. §7 lists the rulings the human makes.

## 1) Context

**Problem:** The proposed Target Loyalty Accrual Architecture (Candidate A) rests on an assumption no expert has reviewed. Coordinator ruling CR-01 (`docs/00-vision/loyalty-canonization/90-status/LEDGER.md`, "Resolved by coordinator") asserted it without an expert advisory:

1. **Fact class:** minted points are a non-financial domain fact, and liability valuation (points × rate) is a financial fact outside "loyalty accrual".
2. **Propagation:** the transactional outbox applies to loyalty accrual only if the target chooses propagation-by-event. Canon does not require it.

The target builds on both: no event, no outbox, balance as a same-transaction projection (TARGET §6). If either assumption fails, the canonization grows from **medium** to **large**. Accrual would become a financial-surface project under ADR-052/053/054/056 (`docs/00-vision/loyalty-canonization/40-deliverables/CANONIZATION-FEASIBILITY-ASSESSMENT.md`, overhaul condition 1).

The independent check (`docs/00-vision/loyalty-canonization/40-deliverables/expert-advisories/H6-FACT-CLASS-CHECK.md`) also found a gap CR-01 never examined. Accrual *converts* a financial input into a non-financial output:

- **Input:** settled theo, a classified financial value. Label `rating_slip.theo`, cents, authority class `estimated` (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47`, `:93`).
- **Output:** points, which sit outside the financial envelope (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:203-207`).

Under Candidate A, that conversion happens exactly at the play-measurement (PM) → Loyalty accrual (LA) boundary. That is where any financial obligation would attach.

**Forces/constraints:**

- ADR-052 (Accepted) defines exactly two financial fact classes. Class A is PFT, fully player-attributed. Class B is table/grind money with no attribution. Partial attribution is rejected (`docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md:37-56`, `:149-151`).
- ADR-054 (Accepted) D1: every authored financial event that meets its class's emission rule emits to `finance_outbox` in the same transaction (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:41`). D6: "Database triggers that perform cross-domain propagation outside the outbox must be removed" (`:120-122`). The surface contract (§4) requires every rendered financial value to carry an authority/source/completeness envelope, and the label is never upgraded (`:157-201`, `:270-282`).
- ADR-058 (**Proposed**) classifies features and selects their transport. Outbox consumers are projection-only and may not author (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:146-152`). Its §4.4 reads broadly (`:138-144`), but it rejects outbox-for-every-mutation (`:307-313`).
- ADR-039 Artifact 4 governs the loyalty liability snapshot: LoyaltyService-owned, "estimated liability (policy-based valuation)" (`docs/80-adrs/ADR-039-measurement-layer.md:163-197`). ADR-039 rejected a trigger on rating-slip close (`:211`).
- FIB §4.4: accrual may not silently include financial truth (`docs/00-vision/loyalty-canonization/00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md:157-168`). FIB §8.3(4): changing a system-wide boundary is a human gate.

**Prior art:**

- Wave-1 classification rules (Accepted practice): points are a "separate unit system outside the SRC envelope". The cents-per-point rate is *policy*, not a fact (§6.2, `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:195`). Comp and entitlement `face_value_cents` *are* classified financial facts, authored at issuance (`:74-75`).
- Wave 2 transactional outbox (PRD-089, closed 2026-05-21): Class A/B `finance_outbox` only. No loyalty producer.
- A precedent that D6 is not applied literally: the PFT→MTL bridge trigger is still live after D6 (`supabase/migrations/20260217215827_mtl_bridge_adjustment_support.sql:199`).

## 2) Scope & Goals

- **In scope:**
  - Fact class of accrued points, of the balance and of liability valuation
  - Fact class and boundary obligations of **settled theo** as it crosses PM → LA
  - Whether accrual, or propagation of its results, requires the transactional outbox
  - Financial-canon admissibility of the three H-3 accrual-trigger options
  - What the migration boundary must add as a result

- **Out of scope:**
  - Choosing the H-3 trigger. H-3 is ruled separately; this RFC only constrains which options are admissible.
  - How liability is valued (rate, snapshot cadence, the CD-34 fix). It is a consumer of the target, not part of it.
  - Comp/entitlement issuance and redemption valuation (the points ↔ currency seam)
  - The pre-existing envelope gap on `estimatedMonetaryValueCents` (`services/measurement/dtos.ts:131-138`). It is logged, and belongs to the financial-surface backlog.
  - Amending any ADR. §7 only names the amendments that would be needed.

- **Success criteria:**
  - Every accrual-adjacent value (settled theo, in-flight estimate, points, balance, liability) has one stated fact class with a governing citation
  - Every financial obligation that attaches to the target is named, and each has an owner in the migration boundary
  - Each H-3 option is marked admissible / admissible-with-record / needs-§8.3(4)-ruling
  - The canonization's magnitude is confirmed as medium or re-sized

## 3) Proposed Direction (overview)

**Keep CR-01's conclusions, but qualify them and anchor them correctly.**

- Accrual stays a non-financial domain operation that *consumes* one financial value (settled theo) and *produces* a non-financial one (points).
- The outbox is not required.
- The one financial obligation that does attach is **surface honesty for settled theo**: it keeps its `estimated` label everywhere it is rendered, and its completeness is derived from the new settlement state, never from the retired `0` sentinel.
- The database-trigger accrual option is excluded unless the human separately rules on the scope of ADR-054 D6.

## 4) Detailed Design

### 4.1 Fact classification

| Value | Proposed class | Governing authority | Notes |
|---|---|---|---|
| Accrued points (ledger `points_delta`) | **Non-financial domain fact** (separate unit system) | Wave-1 §6.3 (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:203-207`) | Neither ADR-052 class applies; both are currency classes |
| Balance / balance projection | **Non-financial** (net of point deltas) | same | Projection of the ledger, per TARGET §6 |
| Points conversion rate | **Policy, not a fact** | Wave-1 §6.2 (`:195`) | Pinned at open (ADR-019 D2) |
| Liability valuation (points × rate) | **Estimated financial valuation**, outside accrual scope | **ADR-039 Artifact 4** + Wave-1 §6.2/§6.3. CR-01 wrongly cited ADR-052/053, which never mention liability | The target changes the point *quantity* that gets valued (conservation, any H-4.11 retro-mint), not the *valuation*. That is an expected input change, not a boundary crossing |
| Settled theo | **Classified financial value, authority `estimated`**. Not an ADR-052 *authored fact*: it is not PFT (so not A) and it is player-attributed (so not B, by R5) | Wave-1 `:47`, `:93`; ADR-052 R5 | See §4.2 |
| In-flight theo estimate | Same label as settled theo, with posture `in_flight` | Wave-1 `:47`; TARGET §2 | Must never be shown as settled |
| Comp / entitlement `face_value_cents` | Classified financial fact at issuance | Wave-1 `:74-75` | Untouched by the target (§5) |

### 4.2 Settled theo crossing PM → LA

- **ADR-054 D1/D2 (outbox, atomic emit) do not attach.** They bind authored Class A/B events only, and settled theo is neither.
- **ADR-054 does not address an in-database read of a derived, labelled value.** The proposed reading is that LA reading PM's settled-theo column is an **in-database read outside ADR-054's emission scope**, not propagation.
- **ADR-054 C2** ("no direct cross-domain writes") is met: under the target, only LA writes `loyalty_ledger`.
- **What does attach — the surface contract:**
  - Every rendering of settled theo carries `authority: estimated`, `source: rating_slip.theo`, and a completeness value.
  - Completeness is currently "partial if gaps / complete if none", with `0` overloaded. Under the target it is **derived from the settlement state**: `settled` → complete, or partial if pause gaps apply; `not_computable` / `abandoned` → `unknown`, never `complete`.
  - The label is never upgraded (D5/C4).
- **What is not carried:** once converted into points, the value leaves the envelope. The accrual fact's provenance envelope *references* settled theo. Any surface that renders that reference inherits `estimated`.

### 4.3 Transport classification (outbox question)

- **Accepted canon:** no outbox is required. ADR-054 D1 binds `finance_outbox` for Class A/B only.
- **Proposed canon (ADR-058):** its broad §4.4 wording could reach loyalty accrual, but its own exemptions cover the target:
  - F2 (settled theo) is read locally.
  - F5 (the balance projection) is a same-transaction projection, not an asynchronous projection input.
  - The standard rejects outbox-for-every-mutation.
- **Proposed classification**, to be *recorded* in the successor PRD rather than assumed:

| Element | ADR-058 class | Transport |
|---|---|---|
| PM settlement (freeze + state + settled theo) | Authoring (telemetry, local derivation) | none |
| LA accrual (mint + ledger row) | Authoring | none |
| Balance projection | Same-transaction projection | none |
| Liability snapshot | Consumer (reads the projection) | none (unchanged) |

### 4.4 H-3 trigger options against financial canon

| Option | Accepted ADRs | ADR-058 (Proposed) | Proposed admissibility |
|---|---|---|---|
| (a) LA server-side drain of "settled ∧ eligible ∧ no ledger row" | Neither forbidden nor required | Conforms **only if classified as a scheduled Authoring command**. As an outbox consumer it would not conform, because consumers may not author | **Admissible with record** (classification stated in the PRD) |
| (b) settle + accrue in one transaction | Not forbidden. C2 is met if LA's own function writes the ledger | Requires a declared transaction discipline | **Admissible.** Its cross-context-command question is ADR-049/SRM, not financial (S-09) |
| (c) DB trigger on settlement | ADR-054 D6 is written without scope; the propagated input carries a financial label; ADR-039 separately rejected a close trigger | — | **Not admissible without a separate §8.3(4) ruling** on D6's scope (or an amendment) |

### 4.5 Security considerations

No RLS, SECURITY DEFINER or context-derivation change follows from this RFC. Whether the accrual actor is the operator or the system (ADR-040, raised in TARGET §11 risk 5) is decided together with H-3, not here.

## 5) Cross-Cutting Concerns

**Magnitude:** confirmed **medium** under H-3 (a) or (b). Additions to the migration boundary (`docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md`):
1. **New control:** settled-theo completeness derived from the settlement state; `not_computable` / `abandoned` never render as `complete` (extends item 11).
2. **Governance record:** the ADR-058 classification table (§4.3) in the successor PRD (extends item 12).
3. **Text fix:** under "must not change", liability is governed by ADR-039 Artifact 4 + Wave-1 §6.2/§6.3, not ADR-052/053 (`:45`).
4. **Clarifying line:** comp/entitlement `face_value_cents` authoring is unchanged by the unified lock discipline, which does reach the issuance transactions (`:46`).

Under H-3 (c), a §8.3(4) crossing is added: an ADR-054 D6 scope ruling or amendment.

**Reporting effects (expected, not boundary changes):**
- Completeness labels on theo surfaces change: records that were `0` become `unknown`.
- Liability totals move as the conserved balance replaces the drifted cache. That is a quantity correction, not a valuation change.

**Observability:** the ADR-054 surface envelope is already the observability contract for settled theo. No new metric is required by financial canon.

**Rollback:** no financial artifact is created, so none needs rolling back. If the human later overturns this RFC, the target's §6 (propagation) and the H-3 option set are the only sections to rework.

## 6) Alternatives Considered

### Alternative A: Treat accrual as a financial operation

- **Description:** Classify accrued points, or the PM → LA crossing of settled theo, as inside the financial system. Accrual emits to an outbox under ADR-054, and the balance becomes an outbox projection.
- **Tradeoffs:** Maximally conservative; one propagation mechanism system-wide. But it contradicts Wave-1 §6.3 (points are outside the envelope). It invents a third fact class ADR-052 does not have (player-attributed estimated values). And it would make LA an outbox consumer that authors ledger rows, which ADR-058 §4.5 forbids.
- **Why not proposed:** no Accepted text requires it. It is the "new fact class / new bus" anti-pattern (CR-01 canon precedent). Magnitude grows from medium to large.

### Alternative B: Keep CR-01 as written

- **Description:** Ratify both CR-01 paragraphs unchanged.
- **Tradeoffs:** Simplest, but carries three defects: the wrong governing authority for liability; the missing surface obligation on settled theo; and no statement that ADR-058 needs a recorded classification.
- **Why not proposed:** the surface obligation is a real control. Without it, retiring the `0` sentinel could silently turn "unknown" into "complete" on theo surfaces.

### Alternative C: Defer H-6 until ADR-058 is Accepted

- **Description:** Hold the fact-class ruling until the transport-selection standard is ratified.
- **Tradeoffs:** Avoids ruling against a moving standard. But it blocks H-3 and the whole Phase 6 gate on an unrelated ratification timeline.
- **Why not proposed:** ADR-058's own exemptions already cover the target. Recording the classification (§4.3) keeps the ruling valid under either outcome.

## 7) Decisions Required

All decisions resolved by the human on 2026-09-18 (the full text is in `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`):

1. ~~H-6(a) fact class~~ → **Ratified, with a wording fix.** Settled theo is a monetary-valued derived measurement under the `estimated` envelope. It is **not** an ADR-052 fact. Wave-1 row 47's Class B listing is over-broad and must be formally amended (successor act). Liability is governed by ADR-039 Art. 4 + Wave-1 §6.2/§6.3.
2. ~~Settled-theo boundary reading~~ → **Ratified, corrected.** Completeness = settlement state **plus the governed gap posture from H-4.6**. The literal "from settlement state" in §4.2 is superseded.
3. ~~H-6(b) outbox~~ → **Ratified.** No loyalty outbox. ADR-058 is recorded downstream but is not load-bearing; re-evaluate if it is Accepted.
4. ~~H-3 option (c)~~ → **Excluded now.** Primary ground: the target's explicit LA-owned obligation. ADR-039 is supporting precedent and ADR-054 D6 corroborates. The exclusion is conditional on ratification of the target.
5. ~~Migration boundary~~ → **Four additions accepted**, with the completeness clarification.

## 8) Open Questions

- The `financial-model-authority` skill was not available during the independent check, so its verdicts come from ADR text. Does the human want the check re-run with the domain skill before ruling? (Coordinator view: the load-bearing anchors were re-verified in the worktree; a re-run is optional.)
- ADR-054 D6: is its intended scope financial-domain only, or all cross-domain triggers? The live PFT→MTL bridge trigger suggests the text is broader than the practice. This matters only if H-3 (c) is kept open.
- Should the pre-existing liability envelope gap (`estimatedMonetaryValueCents`) be filed to the financial-surface backlog now? It is not required by this arc.

## Links

- Terminal (under review): `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` (§6, §13 H-3, H-6)
- FIB: `docs/00-vision/loyalty-canonization/00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md`
- Migration boundary: `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md`
- Feasibility: `docs/00-vision/loyalty-canonization/40-deliverables/CANONIZATION-FEASIBILITY-ASSESSMENT.md`
- Arc ledger (CR-01): `docs/00-vision/loyalty-canonization/90-status/LEDGER.md`
- PRD / EXEC: none. This arc writes neither (FIB §17); a successor directive would.

## References

- Independent check: `docs/00-vision/loyalty-canonization/40-deliverables/expert-advisories/H6-FACT-CLASS-CHECK.md`
- ADR-039: `docs/80-adrs/ADR-039-measurement-layer.md`
- ADR-052: `docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md`
- ADR-053: `docs/80-adrs/ADR-053-financial-system-scope-boundary.md`
- ADR-054: `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md`
- ADR-058: `docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md`
- Wave-1 rules: `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md`
- Transport standard: `docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.md`
