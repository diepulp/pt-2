---
arc: loyalty-accrual-architecture-discovery
phase: 6 (H-6)
artifact: coordinator review of `90-status/H-6-ratification-provisional.md`
date: 2026-09-18
status: assurance (FIB §8.2) — informs the human ruling, does not make it
---

# Review — H-6 Provisional Ratification

**Verdict:** four of the five fixes are **substantiated**. Fix 4's *conclusion* is substantiated, but the *ground it gives* is **refuted** as stated: it is internally inconsistent with decision 2. One conflict is **missing** from the provisional ruling and has to be named before it is recorded. An Accepted rulebook, Wave-1, files rating-slip theo under Class B. The proposed wording "not a financial fact" would quietly overrule that. The FIB §6 and §18 forbid resolving such a conflict "silently".

## Fix-by-fix

| # | Provisional fix | Verdict | Evidence / reasoning |
|---|---|---|---|
| 1 | Reword: theo is "a monetary-valued derived measurement carried under the financial surface envelope with authority `estimated`; not a financial fact or authored financial event under ADR-052" | **SUBSTANTIATED, with a missing conflict** | Correct under ADR-052. Class B is "table-anchored, player attribution absent by construction" (`docs/80-adrs/ADR-052-financial-fact-model-dual-layer.md:49-54`), and R5 rejects partial attribution (`:149-151`). Theo is player-attributed, so it fits neither class. **But** Wave-1 (status *Accepted*, Phase 1.0 sign-off 2026-04-23) lists "rating-slip theo" under `estimated` = "Operational financial fact … (Class B)" (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47`). So two Accepted artifacts disagree. The fix is right to side with ADR-052: Wave-1 derives from it and cannot override it. The ruling must **say so explicitly**, and record Wave-1 row 47 as over-broad for theo (envelope value `estimated`, yes; Class B membership, no). **Why it matters:** read literally, Wave-1 row 47 would make theo a Class B event, which could pull in ADR-054 D1 outbox emission. Practice shows the literal reading was never operated: no `finance_outbox` producer references `computed_theo_cents` (grep over all outbox migrations: 0 hits). |
| 2 | Completeness = settlement state **plus** applicable measurement-gap state | **SUBSTANTIATED** | The RFC §4.2 contradiction is real. It headlines "derived from the settlement state", then allows `settled` → "partial if pause gaps apply". The corrected rule also stops `settlement_state` from becoming a new overloaded sentinel. **Caveat the fix omits:** "measurement-gap state" has to be a *governed, written* input. Today it isn't one. Pause data is unreliable (CD-26: three duration derivations; CD-30: pause-table readers with no live writer in the current RPCs; the only inserts are in 2025 migrations, `supabase/migrations/20251128221408_rating_slip_pause_tracking.sql`). Pause treatment is still undecided (H-4.6). ADVICE: the rule should read "…plus the gap state defined under H-4.6". Until H-4.6 is ruled, the gap input is named but unsourced. |
| 3 | No loyalty outbox; record the transport classification downstream; do not make Proposed ADR-058 load-bearing | **SUBSTANTIATED** | ADR-054 D1 binds authored financial events that meet the class-specific emission rule (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:41`), and that rule is operated for Class A only (ADR-057 D2). Accepted canon is sufficient. **Tripwire to record:** if ADR-058 is later Accepted with its broad §4.4 wording (`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:138-144`), H-6(b) must be re-checked. That is a successor act, not a condition on ratifying now. |
| 4 | Exclude H-3(c) now: a settlement trigger causing Loyalty authoring is "a textbook instance" of D6 | **Conclusion SUBSTANTIATED; stated ground REFUTED** | **The inconsistency:** decision 2 exempts theo from ADR-054 because the ADR's scope is authored financial *events* (`decision_scope: Outbox propagation … surface rendering semantics`, `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:7`). Decision 4 then applies D6 (`:120-122`) as if unscoped to the same non-event value. The ruling cannot scope ADR-054 in one decision and unscope it in the next. By decision 2's own logic, a theo-triggered mint is not financial-event propagation, so D6 alone does not reach it. **The sound ground is independent and stronger:** ADR-039 explicitly rejects a "Trigger on rating_slip close" (`docs/80-adrs/ADR-039-measurement-layer.md:211`; note ADR-039 is "Approved (conditional)", not Accepted). The target's own §4 requires the obligation to have an *owner* (LA, server-side), and a trigger makes that owner implicit. D6 should be cited as corroborating policy intent, not as the governing rule. ~~**Minor:** "ADR-054 itself permits an in-transaction trigger that inserts the outbox row" is an *inference*.~~ **WITHDRAWN 2026-09-18 — the coordinator was wrong.** D2's "Acceptable forms" explicitly list a "`BEFORE INSERT` or `AFTER INSERT` trigger that inserts the outbox row" (`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:66`). The review had read only through `:60`. Caught by the human's second-round text. |
| 5 | Accept the four §5 migration-boundary additions, with the completeness edit | **SUBSTANTIATED** | The additions sit inside the existing "must not change" list and extend items 11 and 12 without widening scope. They apply fix 2 *and* its caveat, so item 1 cites H-4.6 as the gap source. |

## Corrected disposition text (proposed replacement for the provisional §"Resulting H-6 disposition")

> **H-6 — RATIFIED WITH CLARIFICATIONS.**
> - **Points and balance.** Accrued loyalty points and their balance are non-financial domain facts in a separate unit system.
> - **Liability.** Liability valuation remains an estimated financial valuation, governed by ADR-039 Artifact 4 and Wave-1 §6.2/§6.3, outside Loyalty accrual.
> - **Settled theo.** Settled theo is a monetary-valued derived measurement, rendered under the financial surface contract with authority `estimated`. It is not an ADR-052 financial fact or authored financial event. **ADR-052 governs where Wave-1 row 47 lists rating-slip theo under "Operational financial fact (Class B)"; that listing is recorded as over-broad for theo** (the annotation is a successor act).
> - **No outbox.** PM→LA consumption of settled theo is direct domain consumption, not ADR-054 event propagation. Loyalty accrual does not require `finance_outbox`. If ADR-058 is Accepted with its §4.4 wording, this is re-checked.
> - **Completeness.** Completeness of settled theo derives from settlement state together with the measurement-gap state defined under H-4.6. `not_computable` and `abandoned` are never `complete`.
> - **H-3(c) excluded.** Option (c), accrual by database trigger on settlement, is excluded from the target. Grounds: ADR-039's rejection of a rating-slip close trigger, and the target's requirement for a named server-side obligation owner. ADR-054 D6 corroborates the policy intent. Reopening (c) requires a separate human ruling.
> - **Migration boundary.** The four RFC §5 migration-boundary additions are accepted, with the completeness and gap-source clarification.

## Successor items this ruling creates (outside the arc, FIB §17)

1. Annotate Wave-1 row 47: theo carries the `estimated` envelope value but is not a Class B member.
2. Re-check H-6(b) if ADR-058 is Accepted.
3. The liability envelope gap (`services/measurement/dtos.ts:131-138`) goes to the financial-surface backlog.
