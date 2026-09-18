# H-2 — Coordinator Review of the Provisional Ruling

**Reviews:** `H-2-ratification-provisional.md` against `docs/02-design/RFC-LOYALTY-ACCRUAL-THEO-OWNER.md` §7 and the repo.
**Verdict:** 5 clauses; 3 ACCEPTED as written, 2 ACCEPTED WITH AMENDMENT (one vocabulary defect that contradicts the ruling's own ground, one loophole). Nothing refuted.

## Delta vs the RFC, clause by clause

| # | Clause | Delta vs RFC §7 | Verdict |
|---|---|---|---|
| 1 | Owner | = §7.1, plus "under the unified settlement discipline" and the `estimated` envelope | **ACCEPTED.** "Once" matches TARGET §9 and MIGRATION-BOUNDARY item 1. The label is Wave-1's source label (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93`), not a column. H-6's row-47 successor act does not touch row 93. |
| 2 | Eligibility separation | **Corrects** §7.4: RFC said PM "produces settled theo for all rated play". Ruling says PM *attempts to establish* it per settlement-state rules | **ACCEPTED WITH AMENDMENT A1.** The correction itself is right: settled theo "exists only when the state is `settled`" (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:40`), so "produces for all" over-claimed. But see A1. |
| 3 | Consumption contract | Narrows §7.3 to "from raw play inputs"; adds PM ownership of measurement corrections | **ACCEPTED WITH AMENDMENT A2** (loyalty side). The PM-correction clause is ACCEPTED as an owner assignment only (see below). |
| 4 | ADR consequence | "reconciling" instead of "amending" ADR-019 Path 1 + D2 | **ACCEPTED.** It leaves the form (re-read vs amend) to H-5, as H-5(a) poses it. ADR-039 D1 §5 is correctly not bound: A does not force its amendment (H-5(b) stays open). |
| 5 | Candidate B | Reasons match RFC §6; phrased as "with H-6, … displace the label" | **ACCEPTED, precision note.** H-6 ruled the `estimated` *envelope*; the *label* comes from Wave-1 :93. The ground holds read as "displace the Wave-1 label whose envelope H-6 ratified". "Repository evidence demonstrates" is true of **code paths** (RFC §2 finding 2). The local DB holds 0 `compliance_only` slips, and production was not observed. Not a correction. |

## A1 — "rated play" excludes the play this ruling is about (vocabulary collision)

- ADR-014 uses **rated play** for identified, loyalty-feeding play (`docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:39`, `:136`). The ghost visit that yields `compliance_only` slips is explicitly **unrated** (`docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:74`, `:114`). Code maps `gaming_ghost_unrated` → `compliance_only` (`supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:99`).
- Read with ADR-014's meaning, clause 2 scopes PM's measurement to *identified* play only. That silently drops compliance-only slips from PM, contradicting both clause 2's own "independent of accrual_kind" and clause 5's rejection ground, which depends on PM measuring compliance-only play.
- The terminal has the same collision ("rated play record", TARGET §0 item 2). This is the S-12 pattern again; H-1 must carry it.

**A1 (minimal):** replace "for rated play" with "**for every rating-slip record, whether its visit is rated or ADR-014 unrated (compliance-only)**". Add to H-1's vocabulary set: *rating-slip record* (PM's unit) ≠ *rated play* (ADR-014 visit rating).

## A2 — "from raw play inputs" admits a re-derivation from the frozen record

- The qualifier forbids evaluating from raw inputs. But B's entire mechanism is LA evaluating from the **frozen, pinned** record, which a reader can argue is not "raw". The clause's intent, "Loyalty does not … re-derive the measurement" (clause 1), is broader than its words.

**A2 (minimal):** "never evaluates theo, whether from raw play inputs or from the frozen settled record."

## PM-owned measurement correction: accepted as owner assignment only

- This clause is consistent with the target only if it assigns an owner *if* a measurement correction exists. The settled record, its pin and settled theo are immutable (TARGET §9 control 1, `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:118`). Corrections are ledger rows, never edits (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:78`).
- Whether a measurement correction exists at all is H-4.9's "explicit re-settlement fact" question (`docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md:162`).
- **No text change proposed.** Record the reading: *owner fixed now; existence and form stay H-4.9; no edit of a settled record under any reading.*

## Proposed frozen text (A1, A2 applied; changes in bold)

> **H-2 — RATIFIED WITH CLARIFICATIONS.** Candidate A is ratified. Play Measurement owns settled theo; PM establishes it once under the unified settlement discipline and publishes it as `rating_slip.theo` under the governed `estimated` envelope. Loyalty does not own or re-derive the measurement. PM's measurement responsibility is independent of `accrual_kind`: PM attempts to establish settled theo **for every rating-slip record, whether its visit is rated or ADR-014 unrated (compliance-only),** according to the governed settlement-state rules; Loyalty alone determines accrual eligibility. LA consumes settled theo and settlement state and never evaluates theo, **whether from raw play inputs or from the frozen settled record.** Any future correction of the measurement remains PM-owned; Loyalty correction/reversal consumes the governed measurement fact authorized under H-4.9. Ratifying A commits H-5 to reconciling ADR-019 Path 1 and D2 with this ownership model; H-5 determines the form. B is rejected: with H-3 it gains no settlement-timing advantage; it would displace the Wave-1 `rating_slip.theo` label whose `estimated` envelope H-6 ratified; and repository code paths show settled theo serving compliance-only/analytics use independently of Loyalty accrual, so B either transfers non-Loyalty measurement into LA or preserves multiple producers.

**Carried to H-1:** *rating-slip record* vs *rated play* (A1).
