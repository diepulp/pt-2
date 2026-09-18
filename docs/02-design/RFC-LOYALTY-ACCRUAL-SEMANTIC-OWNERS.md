---
id: RFC-LOYALTY-ACCRUAL-SEMANTIC-OWNERS
title: "Design Brief: SRL Owners and Vocabulary for Loyalty Accrual (Phase 6 gate H-1)"
owner: coordinator (Loyalty Accrual Architecture Discovery arc)
status: Accepted — H-1 ruled 2026-09-18 (RATIFIED WITH CLARIFICATIONS; see docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
date: 2026-09-18
affects:
  - docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md (§8 registry; new extension records)
  - docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md (RatingSlipService, LoyaltyService sections)
  - scripts/semantic/srl_intake_lint.py (hard-fail rules)
gate: H-1 of docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13
constrained_by: H-6, H-3, H-2 rulings (docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
---

# Design Brief / RFC: Who Owns Each Loyalty Accrual Meaning (SRL §9.2)

> Purpose: propose the owners and vocabulary that H-1 admits. This RFC decides nothing; §7 lists the rulings. It writes no SRL record (FIB §17). The records are successor acts.

## 1) Context

H-1 asks whether to admit, as an SRL §9.2 amendment, the owners *settled theo → PM*, *accrued points → LD via LA*, *balance → LD (projection → PR)*, plus a vocabulary set. H-2 fixed the settled-theo owner. H-3 added a derived accrual disposition. H-6 fixed the `estimated` envelope.

**The SRL's own rules reshape the question as posed (Class A):**

1. **Owners must be SRM services, not arc responsibilities.** "Every SRL entry binds to an SRM-owned service … A canonical term without an SRM owner is invalid" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:30`). PM, LA, LD and PR are this arc's analysis labels. They bind to RatingSlipService (PM) and LoyaltyService (LA, LD, PR) (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:114-115`).
2. **§9.2 is ADR-backed.** It applies to terms that change "authority, formula, source predicate, result state, projection ownership" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:204-206`). The TIA precedent carries an ADR spine (`docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml:12`). H-1 can admit owners and terms. The record's ADR basis includes the act H-5 produces.
3. **"X vs Y" pairs cannot be admitted as pairs.** Rule 7 forbids a "parallel negative vocabulary"; rejected forms are tracked only "as observed aliases with dispositions" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:156-158`). The terminal's pairs become positive terms, alias dispositions or preflight rules.
4. **Classes are a closed set.** A term must fit §6, and "New classes require ADR review" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:126`). *Theo posture* fits no class.
5. **One SRM owner per extension record** (registry shape, SRL §8). Two owners mean two records.

## 2) Scope & Goals

- **In scope:** the owner binding for each meaning, the admitted term set and classes, alias and preflight treatment of the vocabulary pairs, record packaging, and the SRM ownership gaps the owners expose.
- **Out of scope:** writing the SRL records or amending the SRM (successor acts); the ADR text (H-5); policy values (H-4). Term identifiers carry **no unit suffix** until H-4.3 fixes unit and precision.
- **Success:** every meaning in TARGET §2 has one SRM owner and one class; no pair is admitted as negative canon; every gap between the owners and live writers is registered.

## 3) Proposed Direction

Admit **two SRL extensions**, authored after H-5:
- **SRL-RS-001** (RatingSlipService): what the rating-slip record measures.
- **SRL-LOY-001** (LoyaltyService): what Loyalty makes of it.

Each has an ADR spine (ADR-019 D1, ADR-039 D3, and the H-5 act). Admit **positive terms only** (§4.1). Handle ambiguity through legacy alias dispositions and loyalty hard-fail rules (§4.3). Register the SRM writer gaps (§4.4) as **non-blocking for admission, blocking for the PRD**, following the TIA `table_buyin_telemetry_gap` precedent (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:189`).

## 4) Detailed Design

### 4.1 Admitted terms

| Term | SRM owner | Class (§6) | Status | Anchor to ruled meaning |
|---|---|---|---|---|
| `settled_theo` | RatingSlipService | `telemetry_fact` | canonical | TARGET §2; H-2; H-6 (`estimated` envelope) |
| `in_flight_theo_estimate` | RatingSlipService | `derived_surface_value` | canonical | TARGET §2; ADR-019 D3 |
| `settlement_state` | RatingSlipService | `lifecycle_state` | canonical | TARGET §2 (`settled`/`not_computable`/`abandoned`) |
| `historical_theo` | RatingSlipService | `telemetry_fact` | **candidate** (§9.3) until H-4.8 | TARGET §2 |
| `loyalty_terms` | LoyaltyService | `authored_fact` | canonical | TARGET §2 (pinned at open; stored by RatingSlip, meaning Loyalty's) |
| `accrued_points` | LoyaltyService | `authored_fact` | canonical | TARGET §5 |
| `suggested_points` | LoyaltyService | `derived_surface_value` | canonical | TARGET §2 |
| `accrual_disposition` | LoyaltyService | `lifecycle_state` | canonical | **H-3** (`accrued`/`ineligible`/`not_computable`; derived, not stored). *Missing from the terminal's H-1 list.* |
| `loyalty_balance` | LoyaltyService | `derived_surface_value` | canonical | TARGET §2 (net of ledger deltas) |
| `balance_projection` | LoyaltyService | `derived_surface_value` | canonical | TARGET §2, §6 (read and lock target; conserving control) |

**Why `telemetry_fact` for settled theo.** The class means "non-authoritative operational observation or estimate" (`docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:118`), which matches H-6: an `estimated` measurement, not an ADR-052 fact. `authored_fact` would upgrade its authority (Rule 5). A side effect: SRM "RatingSlip stores telemetry only" (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:455`) becomes *literally true*, so it needs a clarification, not a reversal.

### 4.2 Not admitted as terms (Rule 7), with where each concern goes

| Terminal vocabulary item | Treatment | Reason |
|---|---|---|
| theo posture ∈ {settled, in_flight} | **Not admitted.** The distinction is carried by two term names. | No §6 class fits (it is not an authority label); a new class needs ADR review; two names already remove the ambiguity (S-03). |
| play measurement vs measurement layer (S-12) | **Not admitted.** "Play measurement" is an arc label bound to RatingSlipService, "Gameplay measurement" (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:114`). The ADR-039 measurement layer keeps its meaning. | Not a system term; the collision is prose-only. Handled by a preflight rule. |
| rating-slip record vs rated play (H-2 A1) | **Not admitted as a pair.** *Rated play* stays VisitService/ADR-014's (`gaming_identified_rated`, `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:346-347`). *Rating-slip record* is plain language for the SRM entity `rating_slip`. | Loyalty may not re-admit another context's term. The misuse "rated play record" becomes a hard-fail phrase. |
| balance vs projection | Admitted as **two positive terms** (§4.1). | — |

### 4.3 Legacy alias dispositions and hard-fail rules (SRL-LOY/RS preflight)

- **Aliases (observed → disposition):**
  - `rating_slip.computed_theo_cents` → physical column of `settled_theo`. The SRL mandates no rename.
  - `player_loyalty.current_balance` → physical column of `balance_projection`.
  - `loyalty_ledger.metadata.calc.theo` → reference to `settled_theo`, **not** an authority (TARGET §8).
  - `legacy_theo_cents` → retired (TARGET §8). Distinct from `historical_theo`: that is pre-target *computed* values.
  - `loyalty.theo` UI label → `settled_theo`.
- **Hard-fail phrases (proposed):**
  - unqualified **"theo"** in canonical prose;
  - **"estimated theo"** used as a posture (H-6: `estimated` is an envelope label only);
  - **"rated play record"**;
  - **"measurement"** used for settled theo.
- The scanner's rules are hard-coded for TIA (`scripts/semantic/srl_intake_lint.py:27`). Adding the loyalty rules is part of the successor act.

### 4.4 SRM ownership reconciliation (plpgsql_check + body search, Class B)

Method as in the H-2 RFC §2. There are no triggers on `rating_slip`, `loyalty_ledger` or `player_loyalty`.

| Meaning | Live writers | Outside the proposed owner | SRM today |
|---|---|---|---|
| `settled_theo` | 4: `rpc_close_rating_slip`, `rpc_move_player` (evaluate); `rpc_start_or_resume_visit`, `rpc_create_player_exclusion` (literal `0`) | **2**: VisitService rollover; PlayerService exclusion (`player_exclusion` owner, `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:108`) | Lists 3 writers and omits exclusion (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:1114`) |
| `accrued_points` (ledger rows) | 6 inserters: accrue, redeem, local redeem, manual credit, promotion, mid-session reward | 0 (all Loyalty-domain) | Registers **1 of 6** (mid-session, `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:479`); the mint is unregistered (DI-62) |
| `balance_projection` | 7 updaters, plus 2 provisioning inserts at `0` (`rpc_create_player`, `rpc_activate_player_locally`) | 1: PlayerService provisioning (conservation-neutral: `0` = empty ledger) | Names the column `balance`; the live column is `current_balance` (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:462`) |

**Reading:** the settled-theo owner binding is **true only after S1**. H-3's unified settlement routine makes the Visit and Exclusion RPCs *invoke* PM's routine instead of writing the column. Until then this is a registered gap, not a false admission.

## 5) Cross-Cutting Concerns

- **Enforcement hooks (§4 field 8), per term:**
  - golden vectors per version → `settled_theo`, `in_flight_theo_estimate`;
  - immutability after settlement → `settled_theo`, `settlement_state`;
  - once-per-record key → `accrued_points`;
  - conservation → `balance_projection`;
  - owed-set assertion → `accrual_disposition`.

  All come from TARGET §9; none is new machinery.
- **Sequencing:** H-1 ruling → H-5 act → SRL records (successor) → PRD preflight resolves the §4.4 gaps.

## 6) Alternatives Considered

- **Admit the terminal list as posed** (arc labels as owners, pairs as terms). Rejected: it fails SRL §1 owner binding, Rule 7, and the class registry.
- **One mixed-owner extension.** Rejected: the §8 registry is one SRM owner per extension, and a mixed record hides which service may author what.
- **`authored_fact` for settled theo.** Rejected: it contradicts H-6 and SRL Rule 5.
- **Admit theo posture under a new class.** Rejected: it needs ADR review to carry a distinction that two names already carry.

## 7) Decisions Required

All five were resolved by the human on 2026-09-18. The frozen text is in `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`.

1. ~~Owner binding~~ → **RATIFIED.**
2. ~~Term set and classes~~ → **RATIFIED WITH CORRECTIONS:**
   - `settled_theo` is `telemetry_fact`, *without* negating semantic ownership (`owning_context` ≠ `authority_posture: estimated`).
   - `accrual_disposition`: `may_be_authored_by: none`; no persisted representation.
3. ~~Vocabulary pairs~~ → **RATIFIED.**
4. ~~Packaging~~ → **RATIFIED WITH SEQUENCING CHANGE:** records are authored after **H-4 and H-5**, not after H-5 alone.
5. ~~SRM gaps~~ → **RATIFIED, after correction.** §4.4's row "accrued_points: 6 inserters" was **wrong**: it conflated `loyalty_ledger` with `accrued_points`. Only `base_accrual` is accrued points. Two live second-author paths were found (the mid-session RPC reason and the direct-insert RLS policy). The enforcement *obligation* is frozen; the mechanism is PRD scope.

## 8) Open Questions (not H-1)

- Canonical identifier style: snake_case term identifiers (TIA precedent) versus physical names. This proposes identifiers with physical names as aliases; renames are PRD scope, if ever.
- Whether `loyalty_terms` is one term or four (conversion, rounding, multiplier, eligibility). H-4.1 and H-4.5 may retire parts of it.

## Links

- Terminal §2, §9, §13: `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md`
- Rulings: `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`
- Precedent: `docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml`
- Prior RFCs: `docs/02-design/RFC-LOYALTY-ACCRUAL-THEO-OWNER.md` (§2 method), `RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md`, `RFC-LOYALTY-ACCRUAL-FACT-CLASS.md`
