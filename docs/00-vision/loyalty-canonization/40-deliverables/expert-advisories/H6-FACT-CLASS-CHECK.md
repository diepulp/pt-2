---
arc: loyalty-accrual-architecture-discovery
phase: 6 (H-6 decision support)
advisory: fact-class-and-propagation-check
skill: financial-model-authority
date: 2026-09-18
status: advisory — not governance truth (FIB §7.4)
---

# H-6 Fact-Class and Propagation Check (financial model)

**Summary.** (1) Points are non-financial: **CONFIRM**. (2) Liability is outside §4.4 and CD-34 is a consumer-only defect: **QUALIFY**. The conclusion holds, but CR-01 cites the wrong authority: ADR-052/053 never mention liability. ADR-039 Artifact 4 and Wave-1 §6.2/§6.3 govern it.
(3) Settled theo PM→LA: **ADR-054 propagation obligations do not attach**, but surface obligations do. CR-01 missed this, so **QUALIFY**. (4) H-3: no Accepted financial ADR forbids (a) or (b). Option (c) collides with the unscoped text of ADR-054 D6 and needs an explicit human scope ruling.
(5) Outbox not required for accrual: **QUALIFY** to "not required by Accepted canon". ADR-058 (Proposed) adds a classification-record obligation.
Magnitude: no §8.3(4) crossing under (a) or (b), only two boundary lines and one anchor fix. Under (c), a §8.3(4) crossing that needs an ADR-054 scope ruling or amendment. Skill note: `financial-model-authority` is not installed in this session. Every claim below comes from the ADR text itself.

## 1–2. Fact class (H-6(a))

| Claim | Verdict | Evidence (verified in worktree) |
|---|---|---|
| Points are a non-financial domain fact | **CONFIRM** | Points sit outside the SRC envelope as a separate unit system: `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:203-207`. The conversion rate is *policy*, not a fact: `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:195`. ADR-052 has only two currency classes, A (PFT) and B (grind/table money): `docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md:37-56`. Accrual may not "silently include financial truth": `docs/00-vision/loyalty-canonization/00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md:165` |
| Liability "is a financial fact under ADR-052/053" | **QUALIFY (anchor wrong)** | Grepping ADR-050…058 for "liabilit" returns 0 hits. ADR-053 lists what the system provides and is silent on loyalty: `docs/80-adrs/ADR-053-financial-system-scope-boundary.md:31-44`. The actual governor is ADR-039 Artifact 4, a LoyaltyService-owned snapshot labelled "Estimated liability (policy-based valuation)": `docs/80-adrs/ADR-039-measurement-layer.md:163-197` |
| Liability valuation is outside §4.4 | **CONFIRM** | Valuation = points × a policy rate; §4.4 excludes financial truth (`docs/00-vision/loyalty-canonization/00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md:157-168`) |
| CD-34 is a consumer-side defect | **CONFIRM** | A read composition pairs the latest snapshot with a live rate (`services/measurement/queries.ts:238-271`). It does not write any accrual fact |
| Consequence CR-01 left unstated | **ADD** | The target does move liability *quantity* without changing valuation. Conservation (control 6) and any retro-mint (H-4.11, `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:167`) change `SUM(current_balance)`, which the snapshot prices. That is an expected input change, not a §8.3(4) crossing |
| Pre-existing gap (outside the arc) | log only | `estimatedMonetaryValueCents` is a bare currency number with no envelope (`services/measurement/dtos.ts:131-138`), and it is absent from the Wave-1 inventory. This is a financial-surface gap, not an accrual gap |
| Comp/entitlement seam (points ↔ currency) | **CONFIRM outside accrual** | `face_value_cents` is Class-A-labelled at issuance (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:74-75`). The points cost is derived at issuance (`services/loyalty/crud.ts:866`). The target does not touch valuation. It *does* touch the issuance transactions through the single lock discipline (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:93`), which strains "redemption must not change" (`docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:46`) |

## 3. Settled theo as a cross-context fact (the gap in CR-01)

| Question | Finding | Decisive text |
|---|---|---|
| Is theo an ADR-052 authored fact? | **No.** Wave-1 gives it the *surface* label `estimated`, but under ADR-052 it is neither Class A (it is not PFT) nor Class B (Class B carries no attribution, and partial attribution is rejected, while theo is player-attributed) | `docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md:49-54` · `docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md:149-151` · `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47` · `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93` |
| Does ADR-054 D1/D2 (outbox, atomic emit) attach to PM writing theo? | **No.** D1 binds only "authored financial event[s] that satisfy the class-specific emission eligibility rule", and the classes are A and B. Wave-1 itself scopes outbox mechanics out | `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:41` · `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:33-36` |
| Is "LA reads a column PM wrote" a propagation under ADR-054? | **Silent.** ADR-054 governs Class A/B events and does not address derived, labelled values read in-database. So this is an in-database read outside ADR-054's emission scope. What that implies: nothing in financial canon obliges PM to emit or LA to consume an event. The one thing that still binds is D5/C4: the `estimated` label may never be upgraded wherever theo is rendered | `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:101-116` · `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:270-278` |
| Does C2 ("no direct cross-domain writes … all propagation through the outbox") attach? | Only if PM writes LA's store. Under the target, LA alone writes `loyalty_ledger`. `loyalty_ledger` is not an ADR-052 authoring store anyway | `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:262-264` |
| Obligations that **do** attach | Surface contract: every boundary rendering of settled theo carries the envelope `estimated` / `rating_slip.theo` / completeness. The target retires the `0` sentinel and adds a settlement state, so the completeness mapping (today: "partial if gaps", "unknown when uncomputed") must be re-derived from the state. `not_computable` and `abandoned` must never render as `complete` | `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:157-201` · `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:162` · `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:170` · `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:280-282` |
| Points transformation | Nothing is carried across the conversion into points. Once converted, the value leaves the envelope. The F4 envelope *references* theo, and any surface that renders that reference inherits `estimated` | `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:203-207` · `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:59` |
| ADR-055 / ADR-057 | Do not attach. They are scoped to Class A/B authoring parity and to Class A table anchoring or idempotency | `docs/80-adrs/ADR-055-cross-class-authoring-parity.md:7` · `docs/80-adrs/ADR-057-class-a-table-anchoring-idempotency-clarification.md:7` |

## 4. H-3 options against financial canon

| Option | Accepted ADRs (052–057) | ADR-058 + standard (both **Proposed**: `docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:4`) | Verdict |
|---|---|---|---|
| (a) LA drain | Not forbidden, not obligated (theo is outside D1) | Ambiguous. An async consumer is a graduation criterion that turns a rating-domain telemetry fact into a Projection Input, which requires an outbox (`docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.md:296-316`). But outbox consumers may not author (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:146-152`), and LA authors ledger rows. So "drain as outbox consumer" is non-conformant. Only "drain as a scheduled Authoring command over authoritative reads" classifies | Permitted if classified as **Authoring** (no outbox). ADVICE: record that classification explicitly in the successor PRD (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:168-185`) |
| (b) settle+accrue, one txn | Not forbidden. C2 is met if LA's own function writes the ledger | Allowed with a *declared transaction discipline* (`docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.md:227`). Command ownership is an ADR-049/SRM matter, not a financial one (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:115`) | **No financial obligation** beyond the declaration |
| (c) DB trigger on settlement | D6 is written without scope: "Database triggers that perform cross-domain propagation outside the outbox must be removed" (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:120-122`; audit follow-up `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:335`). The ADR's decision scope is financial. The propagated input carries a financial label. The in-domain PFT→MTL bridge trigger still stands after D6 (`supabase/migrations/20260217215827_mtl_bridge_adjustment_support.sql:199`), so D6 has not been applied literally even inside its own domain | Not "D6 does not apply", but **contested**. Separately rejected by ADR-039 (`docs/80-adrs/ADR-039-measurement-layer.md:211`). ADVICE: do not ratify (c) on silence. It needs an explicit human ruling on D6's scope (a §8.3(4) act) |

## 5. H-6(b) propagation clause

| Clause | Verdict | Reason |
|---|---|---|
| "The outbox applies only if the target chooses propagation-by-event; canon does not require it for a loyalty fact" | **QUALIFY** | True of **Accepted** canon: ADR-054 D1 binds Class A/B `finance_outbox` only (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:41`). **Proposed** ADR-058 §4.4 reads broadly: any authored fact consumed by "projections … dashboards, or derived state" emits through the outbox (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:138-144`). Its own rejection of outbox-for-every-mutation (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:307-313`), the telemetry deferral and the not-a-platform rule (`docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.md:589-600`) exempt the target. F2 is read locally. F5 is a same-transaction projection, not an async projection input (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:83`). The exemption has to be *recorded*, not assumed |
| Rest of (b): one owner per meaning, no second ledger or bus | out of scope | No financial-model reason for it to fail was found |

## 6. Magnitude consequence for `40-deliverables/MIGRATION-BOUNDARY.md`

| Item | Kind | Boundary effect |
|---|---|---|
| Settled-theo completeness derived from settlement state (§3 row 5) | **new control** (one line; extends `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:25-30`) | none |
| ADR-058 classification recorded in the successor PRD: PM settlement = Authoring (telemetry, local derivation); accrual = Authoring; F5 = same-transaction projection; outbox not required, with the reason stated | **governance record** (adds to `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:31-36`) | none |
| "Must not change" anchor: liability governed by ADR-039 Artifact 4 + Wave-1 §6.2/§6.3, not ADR-052/053 | **text fix** at `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:45` | none |
| Issuance `face_value_cents` authoring unchanged under the lock unification | **clarifying line** beside `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md:46` | none |
| H-3 = (c) | **ADR-054 D6 scope ruling or amendment** | **§8.3(4) crossing** (`docs/00-vision/loyalty-canonization/00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md:454`) |
| Financial-surface project | none required. The liability envelope gap predates the arc and sits outside it | — |

## 7. Recommended H-6 ruling wording

ADVICE: "H-6 STANDS AS QUALIFIED. Points are non-financial. Liability valuation stays outside §4.4, under ADR-039 Artifact 4 and Wave-1 §6.2/§6.3, and CD-34 is a consumer defect. Settled theo is an in-database read that ADR-054's emission scope does not reach, but it stays `estimated`, and settlement state drives its completeness. No outbox is required by Accepted canon. The successor PRD records the ADR-058 classification. H-3 (c) is not admissible without a separate ADR-054 D6 scope ruling."
