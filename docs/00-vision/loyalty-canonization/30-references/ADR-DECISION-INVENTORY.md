---
arc: loyalty-accrual-architecture-discovery
phase: 1
agent_role: adr-corpus
evidence_class: A (governed intent) — with explicitly labelled B cross-checks where a governed claim was verified against the worktree
date: 2026-09-17
status: working-evidence (FIB §8.1 — not a constitutional act)
authority: ../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md §6, §12, §14 Phase 1, §18
brief: ../10-requirements/PHASE-1-RECON-BRIEF.md
worktree: /home/diepulp/projects/pt-2/trees/feat/org-graph (branch feat/org-graph)
---

# ADR Decision Inventory — Loyalty accrual and its adjacent producers/consumers

## Summary (5 lines)

1. **80 decision rows** across 24 governed sources (17 ADRs, the SRM v4.27.0, the SRL, one ADR-referenced "decision-frozen" note, the Metric Provenance Matrix, the propagation register) plus **two pre-harness proposals** (canonization strategy; ADR-068 draft) inventoried as evidence, not constraints.
2. **No ratified decision names the accrual theo owner.** ADR-019 binds *policy inputs* to the slip snapshot and says "DB computes theo → points" *at accrual* (DI-06); ADR-039 D3 materializes theo *at close* for *measurement* and, by its own D1 §5, classifies measurement artifacts as "derived, not authoritative" (DI-21/DI-24). These two ratified decisions are the load-bearing conflict (C-1) and neither states which value accrual consumes.
3. **The SRM does not register `rpc_accrue_on_close` at all** (grep of `SERVICE_RESPONSIBILITY_MATRIX.md` for `accrue` returns nothing), while it registers `computed_theo_cents` under RatingSlipService with three writing sites. The canonical registry knows the close-time theo and does not know the mint site.
4. **No loyalty SRL record exists** (Admitted Extension Registry has only SRL-TIA-001, `SEMANTIC_RESPONSIBILITY_LAYER.md:180-185`); "theo", "accrual", "balance" are SRM-owned columns/RPCs but not SRL-admitted terms, so SRL Rule 1 makes none of them formally canonical vocabulary today.
5. **Provisional dispositions (66 governed rows):** 24 `retain`, 18 `retain with clarified scope`, 2 `supersede in part` (DI-05 cached balance; DI-06 "DB computes theo at accrual"), 1 `supersede` (DI-18 `loyalty_earn_config`), 8 `implementation-specific / no longer architectural`, 13 `not relevant to target architecture`; the remaining 14 rows (ADR-068 candidates, strategy, register) are evidence with no disposition. Phase 5 decides.

---

## 0. Method and labelling

- **Class A** rows: what a ratified/proposed governance artifact *says*, quoted with `path:line`. **Class B** marks appear only where I re-verified a governed claim against a migration, the SRM, or — for TypeScript sites a decision names — GitNexus `context()` under the amended brief rule 6 (index `6b8d9372`; every result was `epistemic=lower-bound` and is closed by a worktree grep in §4.3). No service code was read beyond those closures; call chains are the recon agents' scope.
- **"Architecture vs accommodation"** applies FIB §3 Q9–Q10: *architecture* = a responsibility, meaning, ownership, or invariant that would survive renaming every implementation site; *accommodation* = a decision whose reason is an implementation constraint (performance, a bug, an existing RPC name, a migration path).
- **Disposition vocabulary** is FIB §12 verbatim. Confidence: H / M / L.
- Column "Fixes" uses: *authority* (semantic ownership of a meaning) · *formula* · *ownership* (table/context) · *timing* · *propagation* · *control* · *vocabulary* · *scope*.
- Prior-doc claims are tagged `[prior: …]` and marked `VERIFIED 2026-09-17` / `STALE (differs: …)` / `NOT RE-VERIFIED (reason)` in §4.

Governance standing of the non-ADR sources (asked for by the brief):

| Source | Standing | Why |
|---|---|---|
| `SERVICE_RESPONSIBILITY_MATRIX.md` v4.27.0 | **governance** (status `CANONICAL`, `:5`) | SRL Authority Order puts ADR → DTO → tests → thesaurus; SRM is the ownership register the ADRs bind to (`SEMANTIC_RESPONSIBILITY_LAYER.md:62-73`). Note `CLAUDE.md` still cites v4.11.0 — stale pointer, not a conflict. |
| `SEMANTIC_RESPONSIBILITY_LAYER.md` | **governance** (rules 1–8) | Enforcement rules are stated as MUST; only TIA has an admitted record. |
| `LOYALTY-EARN-CONFIG-WIRING-CONTEXT.md` | **governance by reference** | status `decision-frozen` (`:3`); ADR-045 header "Amends: LOYALTY-EARN-CONFIG-WIRING-CONTEXT.md (D1 frozen…)" (`ADR-045-point-conversion-two-knob-model.md:6`) — an accepted ADR treats its D1 as frozen. |
| `METRIC_PROVENANCE_MATRIX.md` | **governance** for surfaces (ADR-041 D3) | binds surface EXEC-SPECs, not accrual itself. |
| `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` | **register of candidate dispositions**, not decisions | entries carry `disposition:` fields but the loyalty program is marked `(candidate)` (`:72`); the Directive governs PRD intake, it does not ratify architecture. |
| `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md` | **proposal** | header `Status: Proposed` (`:3`); none of its §6 ten "required decisions" has since appeared in an ADR (ADR-062…068 are printing/harness/e3); its §8 Phase-0 exit gate never closed. Pre-harness (2026-06-21). |
| ADR-068 | **unratified evidence of a superseded framing** (`ADR-068…:39-46`) | Decision section blank (`:123-125`); `authority.authoritative_site: null` (`:15`). |

---

## 1. Decision inventory (Class A)

Legend for "A/Acc": **A** = architecture · **Acc** = implementation accommodation · **A/Acc** = mixed (reason given).

### 1.1 ADR-014 — Ghost gaming visits & non-loyalty play (Accepted 2025-12-05)

| ID | Anchor | Decision (load-bearing phrase) | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-01 | `ADR-014…:46-48` | "VisitService is responsible for tracking **all gaming sessions** … Loyalty is layered on top and applies only where the patron is identified and the visit is explicitly marked as eligible for rating." | control (eligibility), ownership | none | A | — | **retain** · eligibility gate is a domain boundary independent of any site · H |
| DI-02 | `:159-165` | Accrual rules operate "**only** on visits that satisfy **all**": identified, gaming, rated. | control | SRM `visit_kind` enum (`SRM:484-490`, B-verified) | A | — | **retain** · same as DI-01, enum already canonical · H |
| DI-03 | `:152-157` | Rating slip "is a vehicle for capturing **play telemetry**"; whether it drives loyalty is determined by the parent visit "and high-level business rules in LoyaltyService." | ownership (measurement vs policy) | none | A | ambiguous with DI-60 (what "telemetry" includes) | **retain with clarified scope** · fixes that RatingSlip measures and Loyalty decides, but "business rules in LoyaltyService" does not say which computations are Loyalty's · M |
| DI-04 | `:115-119, :240-246` | Ghost telemetry "explicitly excluded from loyalty accrual"; later association to a Player "does **not automatically** re-run loyalty accrual." | control, timing | none | A | — | **retain** · a no-retroactive-accrual rule the target must carry · H |

### 1.2 ADR-019 v2 — Loyalty points policy, ledger model (Accepted 2025-12-12)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-05 | `ADR-019…:29` | "append-only ledger (`loyalty_ledger`) plus a cached balance (`player_loyalty.current_balance`)" | ownership, representation | tables | A (ledger) / Acc (cache — no reason given beyond convenience) | C-4 (cache vs SUM(ledger)) | **supersede in part** · ledger authority retain; cache-as-second-representation is the L-03 split the envelope's `inv-ledger-balance-conservation` records as uncontrolled · M |
| DI-06 | `:33` | Path 1 Base Accrual: trigger "Rating slip close"; "DB computes theo → points and mints a ledger credit" | timing, authority (theo computed on the accrual path) | "DB" (generic) | A (timing) / Acc (binds theo computation to the mint step without stating why theo is Loyalty's to compute) | **C-1** with DI-24 | **supersede in part** · the "close triggers accrual" timing is architecture; the "DB computes theo *at accrual*" clause is exactly the question §3 forbids assuming · M |
| DI-07 | `:38-45` | D1 formula `theo = (average_bet × house_edge/100) × total_decisions`; `base_points = round(theo × points_conversion_rate)`; "Base accrual never mints negative points" | formula | none | A | C-2 (`round` vs earn-config `floor`); SQL defaults (house_edge 1.5, dph 70) are not in D1 `[prior: recon §1]` | **retain with clarified scope** · algebra retain; rounding clause superseded by DI-68; defaults are undocumented policy · M |
| DI-08 | `:47-59` | D2 "Canonical: `rating_slip.policy_snapshot->'loyalty'`"; LoyaltyService RPCs "MUST NOT read" `game_settings`; "RatingSlip/Visit flow must populate the snapshot" | authority (policy inputs), ownership (population) | column | A | required-field list lacks `rounding_policy` (added by DI-68) | **retain** · the pin-policy-at-start rule is the one thing all prior docs agree on `[prior: recon §4 row 4 — VERIFIED at ADR level]` · H |
| DI-09 | `:61-65` | D3 "Authoritative: DB RPCs mint ledger entries…"; "Reference only: TypeScript (`lib/theo.ts`) for UI previews/suggestions + tests"; "Deterministic RPCs do not accept computed points as inputs" | authority (server), control | `lib/theo.ts` | A (server authority, no caller-supplied points) / Acc (naming a TS file as "reference") | envelope control gap: no golden vectors bind `lib/theo.ts` to SQL; B: one production importer (`services/player360-dashboard/crud.ts:21`), zero test importers — §4.3 | **retain with clarified scope** · "reference" is an unbound status; the target must say whether a TS theo evaluation may exist at all · M |
| DI-10 | `:86-92, :211` | P3 "All LoyaltyService RPCs must be created as **SECURITY INVOKER** (never SECURITY DEFINER)" | control | all loyalty RPCs | Acc | STALE as "all": SRM lists `rpc_snapshot_loyalty_liability` SECURITY DEFINER (`SRM:479`); ADR-044 D6 defines a SECURITY DEFINER redeem RPC (`ADR-044…:151`); `rpc_accrue_on_close` itself is INVOKER (B: `20260318131945…:194`) | **implementation-specific / no longer architectural** · security mode is governed by ADR-018/024, not by loyalty semantics · M |
| DI-11 | `:112-119` | P5 idempotency: `idempotency_key` on all mutating RPCs; base accrual `UNIQUE (source_kind, source_id, reason)` | control (once-per-slip) | index shape | A (once-per-slip) / Acc (column names) | actual index is `(casino_id, rating_slip_id) WHERE reason='base_accrual'` `[prior: recon §2.2 — NOT RE-VERIFIED, accrual-core scope]` | **retain with clarified scope** · "a slip accrues at most once" is architecture; the index is not · H |
| DI-12 | `:131-137, :159-169` | P7 `evaluate_mid_session_reward_policy` is "a pure suggestion helper … **does not** insert ledger entries" | control (estimate ≠ settlement) | RPC name | A | strategy §27 asks whether the mid-session path is dead; SRM still lists `rpc_issue_mid_session_reward` as a *minting* contract (`SRM:479`) | **retain with clarified scope** · the estimate/settled distinction is architecture; the surface's fate is open (DI-51 item 8) · M |
| DI-13 | `:144-146` | RPC contract `rpc_accrue_on_close(rating_slip_id, idempotency_key)`: "computes theo/points from `policy_snapshot.loyalty`, inserts `base_accrual` entry if absent, updates balance" | names the mint site; timing | `rpc_accrue_on_close` | Acc ("if existing RPC names are already wired, keep names", `:142`) | C-1 | **implementation-specific / no longer architectural** · a contract sketch, explicitly name-agnostic; the envelope's `mint_points_rpc` site is this · M |
| DI-14 | `:121-129` | P6 `SELECT … FOR UPDATE` on `player_loyalty` for debit RPCs; one transaction | control | — | Acc | — | **implementation-specific** · concurrency mechanics · H |
| DI-15 | `:71-81` | P1 canonical `loyalty_reason` write set: `base_accrual, promotion, redeem, manual_reward, adjustment, reversal`; legacy values write-prohibited | vocabulary | enum | A | strategy §29 proposes different names (`promotion_reward`, `redemption`, `manual_credit`); ADR-029 D5 binds to the ADR-019 names (`ADR-029…:167-169`) | **retain with clarified scope** · ratified vocabulary stands until an SRL record admits a replacement · M |
| DI-16 | `:251` | Validation: "Golden fixtures: TS reference formula matches DB RPC outputs" | control | — | A (control) | envelope `inv-one-theo-authority` gap 2: "No shared golden vectors bind lib/theo.ts to calculate_theo_from_snapshot" — articulated, never built | **retain** · a required control that was never implemented is still governed intent · H |

### 1.3 ADR-033 — Reward domain model scaffolding (accepted 2026-02-05)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-17 | `ADR-033…:29-35, :51-56` | "RewardDefinition (Catalog) is separate from Issuance events"; points comps "redeemed via `loyalty_ledger` debit" | ownership (redemption side) | tables | A | — | **not relevant to target architecture** · downstream of the balance; consumes accrual output only · H |
| DI-18 | `:36-38, :123-131` | `loyalty_earn_config` with `points_per_theo`, `default_point_multiplier`, `rounding_policy` as "casino-scoped earn configuration" | formula source, vocabulary | table | Acc | superseded by DI-67/DI-68 (table inert); vocabulary `points_per_theo` ≠ ADR-019 `points_conversion_rate` | **supersede** · already superseded in effect by ADR-045 D2; the table is dead policy surface · H |
| DI-19 | `:45, :237, :273` | Non-goal: "Retroactive re-rating / recomputation pipelines"; DoD "No retroactive recompute required" | scope, control | — | Acc (MVP scoping) | strategy §6 item 6 / register L-05 want a compensating-reversal model that does not exist | **implementation-specific / no longer architectural** · an MVP non-goal, not a rule; the target must still decide the correction model · M |

### 1.4 ADR-039 — Measurement layer (Approved conditional, 2026-03-01)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-21 | `ADR-039…:55-61` | D1: Measurement Layer is a governed exception; "Measurement artifacts must be reproducible from domain truth — **they are derived, not authoritative**"; domain-owned materializations permitted when "write authority stays within the owning context" | authority (measurement is non-authoritative) | — | A | **C-1**: Artifact 1 (`computed_theo_cents`) is listed as a *measurement artifact* (`:71-92`) and is therefore "derived, not authoritative" by D1 §5 — yet the H-2 analysis proposes it as accrual authority (Candidate A) | **retain** · the measurement/authority distinction is the cleanest architectural statement in the corpus and cuts against both e3 candidates as framed · H |
| DI-22 | `:71-92` | Artifact 1: `computed_theo_cents` owned by RatingSlipService; "materialized at slip close via `calculate_theo_from_snapshot`"; "set once at close, immutable thereafter"; purpose: discrepancy vs `legacy_theo_cents` | ownership, timing, immutability | RPC + SQL function | A (ownership, immutability) / Acc (purpose limited to legacy comparison) | F7: nothing says accrual consumes it `[prior: H-2 §2 F7 — VERIFIED]` | **retain with clarified scope** · scope = measurement; silent on accrual · H |
| DI-23 | `:163-197` | Artifact 4: "Points are the canonical source of truth … Dollar valuation is a policy-based derivation"; UI must label "Estimated liability" | authority (points vs valuation), vocabulary | table + RPC | A | derivation reads `SUM(player_loyalty.balance)` (`:193`) — the cache, not the ledger (C-4); SRM column is `balance` (`SRM:462`) while ADR-019/044 say `current_balance` — vocabulary drift, Class B to settle | **retain** · downstream; the points/valuation split is architecture · H |
| DI-24 | `:199-213` | D3: "`rpc_close_rating_slip` is extended to materialize `computed_theo_cents` … computed once, stored, and immutable thereafter"; rejected client-side: "theo formula is domain logic"; rejected per-row view: "O(n) function calls"; invariant NULL-while-open / set-once / CHECK | timing, names site | `rpc_close_rating_slip` | **Acc** — the stated reason is aggregation performance (`:205-209`), not accrual semantics; the immutability invariant is A | **C-1** with DI-06; the default-to-`0` failure posture is **not in ADR-039's text** — it lives in a DA review note (`EXEC-045-PRECOMMIT-REVIEW.md:65`) and a migration comment (`20260307114918…:123`) | **retain with clarified scope** · keep "a closed slip carries an immutable theo measurement"; the target decides whether that measurement is also the accrual basis, and must decide the undocumented `0` posture explicitly · H |
| DI-25 | `:215-226` | D4: cross-context views "No business logic … Views are terminal read surfaces"; "No application writes … based on measurement view outputs" | control (consumers) | — | A | — | **retain** · binds downstream consumers of theo/ledger correlation · H |
| DI-26 | `:232-255` | Constraints: measurement must not "Create alternative sources of truth"; must "distinguish canonical truth from valuation" | authority | — | A | the two theo evaluations are precisely an alternative-source-of-truth condition | **retain** · H |
| DI-27 | `:351, :4` | Approval Condition 3: "ADR-039 status must not advance to Accepted until SRM registration is complete" | lifecycle | — | Acc | SRM registration **exists** (`SRM:1095-1113`, `computed_theo_cents` at `:1110`) but the status line still reads "Approved (conditional…)" (`:4`); GF-001 explains editing it trips `validate_governance.py` | **implementation-specific / no longer architectural** · housekeeping; but the e3 recon's claim that the condition still *holds* the ADR down is STALE (§4) · M |
| DI-28 | `:211` | Rejected "Trigger on rating_slip close" (ADR-018 burden) | control (mechanism) | — | Acc | ADR-054 D2 later *accepts* same-transaction triggers as atomic (`ADR-054…:66`) | **implementation-specific** · mechanism preference, not architecture · H |

### 1.5 ADR-040 — Identity provenance (Accepted 2026-03-06)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-29 | `ADR-040…:40-51` | INV-8 amended: "execution identity must be derived exclusively from the RLS session context established by `set_rls_context_from_staff()`" | control | — | A (security) | — | **retain** · binds any accrual RPC, new or old · H |
| DI-30 | `:348` | "`loyalty_ledger.staff_id` now always reflects the authenticated actor" | provenance of the accrual fact | column | A | open: if accrual becomes a server-side consequence of close (DI-71), the "actor" of the ledger row is the closer, not a Loyalty operator — undecided | **retain** · Phase 2 must state who the accrual actor is · H |

### 1.6 ADR-052 · 053 · 054 · 055 · 056 · 057 — Financial fact model and propagation (Accepted Apr–May 2026)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-31 | `ADR-052…:37-65, :106-127` | Two financial fact classes; `fact_class`/`origin_label` discriminators; "Inference is forbidden" | vocabulary, authority (financial) | PFT, TBT | A | loyalty is not in the taxonomy; strategy §35 says do not force it in without an ADR | **not relevant to target architecture** (adjacent boundary) · loyalty points are not a financial fact class; the *pattern* (explicit immutable classification) is reusable, the labels are not · H |
| DI-32 | `ADR-052…:69-81` | Table-first anchoring for financial events | ownership (financial) | — | A | — | **not relevant** · H |
| DI-33 | `ADR-053…:31-78, :136` | "The system does **not** provide financial truth … reconciled totals"; reconciliation is external; "any feature proposing an authoritative total … must amend or supersede this ADR first" | scope boundary | — | A | FIB §4.4 excludes "financial truth" from accrual; FIB §18 stops if financial boundaries must change | **retain** (as boundary) · theo is theoretical win, not cash, so accrual sits outside ADR-053 — but a target that labels theo "actual" would collide; watch item · H |
| DI-34 | `ADR-054…:39-71` | D1/D2 outbox "sole propagation path" for "every authored financial event"; atomic same-transaction, literal `BEGIN…COMMIT` | propagation | `finance_outbox` | A | scoped to financial events; `loyalty_outbox` is a separate SRM-owned table (`SRM:451, :480`) with no ADR binding it to D1/D2 | **retain with clarified scope** · precedent, not obligation, for loyalty propagation until an ADR extends it · M |
| DI-35 | `ADR-054…:83-131` | D4 consumers projection-only; D5 origin label immutable in transit; D7 "UI MUST NOT recompute financial state" | propagation, control | — | A | — | **retain with clarified scope** · the consumer discipline is the pattern the FIB §10 "consumer responsibility" needs; the label set is financial-only · M |
| DI-36 | `ADR-054…:120-123, :262-264` | D6 "No Hidden Triggers" for cross-domain propagation; C2 "No service may update another domain's authoritative store directly" | control | — | A | **C-5** with ADR-049 direction (a RatingSlip-owned command writing `loyalty_ledger` would be a direct cross-domain write) | **retain with clarified scope** · the rule is financial-scoped by its ADR, but the SRM cross-context rule (`SRM:1188`) says the same generically · M |
| DI-37 | `ADR-055…:55-123` | P1–P4 envelope/discipline/strictness parity across financial classes | propagation | — | A | — | **not relevant** · financial classes only · H |
| DI-38 | `ADR-056…:86-111` | D6 relay lifecycle metadata is not financial meaning; D7 I1–I4 (atomicity, durability, idempotency, replayability) | propagation (mechanism) | relay route | Acc (runtime choice) / A (I1–I4) | — | **not relevant** for the mechanism; I1–I4 are reusable proof shapes (strategy §36) · H |
| DI-39 | `ADR-057…:130-165` | Class A outbox emission requires `rating_slip_id` resolving to same-casino `rating_slip.table_id` | adjacency (rating_slip as finance anchor) | — | A | — | **not relevant** · rating_slip is an anchor for finance here, not a loyalty producer · H |

### 1.7 ADR-062 · 063 · 064 (printing) — Loyalty instrument printing (Accepted Jun–Jul 2026)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-40 | `ADR-062…:120-126, :159-161` | Printing "authors **no** reward/financial fact"; "a print failure … MUST NOT create, mutate, authorize, redeem, or financially reclassify a loyalty instrument" | control (consumer does not author) | `InstrumentPrinting` submodule | A | — | **not relevant to target architecture** · two hops downstream of accrual (redemption → instrument → print); worth citing only as an exemplar of "consumer never authors" · H |
| DI-41 | `ADR-063…:72-118` | D1–D7 localhost trust boundary, agent idempotency, failure vocabulary | control (transport) | print agent | Acc | — | **not relevant** · deployment/trust of a printer agent · H |
| DI-42 | `ADR-064-loyalty-printing…:68-148` | D1–D7 browser-iframe pilot exception, "CLS-007 without CLS-003 (no authoring)" | scope (transport) | — | Acc | — | **not relevant** · same reason · H |

### 1.8 ADR-064 (refreeze) · 065 · 066 · 067 — Harness (only what binds semantic authority)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-43 | `ADR-064-governance-ruling…:54, :58, :72` | `human_decision_required` fires only on (a) contested/unratified authority, (b) frozen-decision conflict, (c) ownership/semantics unestablished; "The ADR corpus, SRM, and SDLC taxonomy remain their own single sources of truth"; "the theo authority remains contested" | control (who decides) | — | A (governance) | — | **retain** · confirms the Phase 5 owner decision is a human act (FIB §8.3 item 1), not a harness output · H |
| DI-44 | `ADR-065…:49-59, :63` | "A ratified observation is not a ratified authority decision"; `authoritative_site` "is **never invented**"; invariant "at most one active ratified `authoritative_site` … per `(meaning, authority_scope)`"; "canonical" reserved for semantic identity; scoped authority ("estimate authority vs settlement authority vs reporting authority") is admissible | authority (process + shape) | — | A | — | **retain** · two consequences for this arc: (i) any target naming an owner crosses §8.3(1); (ii) a target with *scoped* theo meanings (measurement scope ≠ accrual scope) is permissible only if the scopes are genuinely distinct, which C-1 makes a live question · H |
| DI-45 | `ADR-066…:100, :119` | SGSL does not authorize "Loyalty remediation itself"; "Not resolving the Loyalty `e3` authority question" | scope (harness) | — | A (governance) | — | **retain** (process) · binds nothing semantic about accrual · H |
| DI-46 | `ADR-067…:80, :199` | "Ranking, ordering, scoring, or tie-breaking competing authority sites is forbidden to every class, and ratifying an `authoritative_site` is reserved to a different FIB's gate entirely" | authority (process) | — | A (governance) | — | **retain** (process) · this FIB is now that "different FIB"; its Phase 6 gate is the reserved act · H |

### 1.9 ADR-068 — Proposed, superseded framing (evidence only; NOT constraints)

| ID | Anchor | Candidate decision (unratified) | Fixes | Names impl. | Standing | Note |
|---|---|---|---|---|---|---|
| DI-47a | `ADR-068…:71-76` | Four decision questions: owner; conform/supersede D3; subordination rule; failure posture in or out of the decision | authority, control | `rpc_close_rating_slip`, `rpc_accrue_on_close` | evidence of the *question shape*, not of an answer | The question set presupposes the answer is one of two existing sites (FIB §2 agenda correction). Carry forward only questions 3–4 (subordination; failure posture) as Phase 2 inputs. |
| DI-47b | `:104-118` | Recommendation A + C with R1 "Unknown is not zero", R2 "owner's stored precision", R3 "abandoned-slip theo is the owner's rule" | control, formula precision, timing | `rating_slip.computed_theo_cents`, `calculate_theo_from_snapshot` | advice, blank Decision (`:123-125`) | R1 and R3 restate real gaps (DI-24's undocumented `0`; DI-70's stale close) regardless of which owner is chosen; R2 is a precision policy nobody has ratified. |
| DI-47c | `:98-100` | Companion rule C: "`calculate_theo_from_snapshot` is the only theo formula, and no site evaluates theo other than through it" | formula | SQL function | advice | Consistent with DI-07/DI-16; the H-2 analysis itself notes C "settles nothing" about the value (`H-2…:80`). |

### 1.10 Other ADRs found by corpus grep (`theo|loyalty_ledger|accru|rating_slip.*close`)

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-66 | `ADR-045-point-conversion…:36-44` | D1: earn rate = `game_settings.points_conversion_rate` (per casino, per game type); redemption value = `loyalty_valuation_policy.cents_per_point`; "No other table, constant, or configuration may independently define a conversion rate" | formula source (policy of record) | two tables | A | apparent tension with DI-08 (snapshot is the source *at accrual*) — compatible as source-of-record vs pinned copy, but no ADR says so | **retain** (with the record/pin distinction made explicit) · H |
| DI-67 | `:46-48` | D2: "`loyalty_earn_config` remains deprecated … inert" | formula source | table | Acc | supersedes DI-18 | **retain** · H |
| DI-68 | `LOYALTY-EARN-CONFIG-WIRING-CONTEXT.md:100-123` | D1 `game_settings` canonical earn-rate source; D3 rounding hardcoded `'floor'` *in the snapshot*; D4 `rpc_accrue_on_close()` honors `rounding_policy` from snapshot, "COALESCE to 'floor' for old snapshots" | formula (rounding), timing (pin at start) | `rpc_start_rating_slip`, `rpc_accrue_on_close` | A (pin-at-start) / Acc (`floor` chosen because "Sub-1-point impact") | **C-2** with DI-07 (`round`) | **retain with clarified scope** · rounding belongs to the snapshot (architecture); which function applies it is not fixed here · M |
| DI-69 | `ADR-044…:46, :149-176` | D1 "Loyalty entitlement (`player_loyalty`: balance + tier) crosses the company boundary. Loyalty accounting (`loyalty_ledger` …) does not."; D6 debit guard `UPDATE player_loyalty SET current_balance = current_balance - p_amount WHERE … current_balance >= p_amount`; "Accrual and redemption both execute locally … update the local `player_loyalty.current_balance` row" | ownership (boundary), representation (cache as guard) | RPC | A (boundary) / Acc (cache as concurrency guard) | **C-4**: makes the cache load-bearing for redemption, the opposite of strategy §18–20 and the envelope's `inv-ledger-balance-conservation` | **retain with clarified scope** · the entitlement/accounting boundary is architecture and is adjacent; the cache-as-guard is a downstream balance question — flag for Phase 2, do not resolve here · M |
| DI-70 | `ADR-026…:327-336, :299` | INV-RS-1 slips are visit-scoped; gaming-day rollover closes active slips (`status='closed', end_time=now()`); note recommends "consider calling `rpc_close_rating_slip` in a loop instead of direct UPDATE" | timing (stale close path) | direct UPDATE vs RPC | A (rollover rule) / Acc (direct UPDATE) | stale slips get `computed_theo_cents = 0` (B: `20260307114918…:554-562`, "abandoned, no meaningful theo"); **no decision says whether a stale-closed slip accrues** | **retain with clarified scope** · the rollover rule stands; its accrual consequence is an unwritten decision (§6 Q-7) · H |
| DI-71 | `ADR-049…:174-192` (Proposed) | "composite operator actions of this class should move behind a single server-side command contract"; instances named: `handleMovePlayer` (move + loyalty accrual), `handleCloseSession`; "bounded-context data ownership at the table level remains unchanged"; packaging deferred | timing/atomicity direction | hooks named as smells (both exist at `components/modals/rating-slip/rating-slip-modal.tsx:304`, `:326` — §4.3) | A (direction) / Acc (packaging deferred) | **C-5** with DI-36; ADR-049 itself says a command-level cross-context write "is a new architectural step" needing SRM amendment (`:189`) | **retain with clarified scope** · Proposed only; the direction is the one ratified-adjacent statement that treats close+accrual as one operator obligation · M |
| DI-72 | `ADR-029…:167-169` (Proposed) | D5: `points_earned` = `loyalty_ledger.reason IN ('base_accrual','promotion') AND points_delta > 0` | consumer vocabulary | view/RPC | A | binds to DI-15 names | **not relevant** (consumer obligation) · the target owes this consumer a stable reason vocabulary, nothing more · M |
| DI-73 | `ADR-036…:141` | D7: import "is never written to `loyalty_ledger` or `player_loyalty`" | control (boundary) | — | A | — | **retain** · a producer-exclusion rule; note `legacy_theo_cents` import is ADR-039's, not ADR-036's · H |
| DI-74 | `ADR-041…:30-41` + `METRIC_PROVENANCE_MATRIX.md:76-91` | D1 every surface EXEC-SPEC declares truth class/provenance; MEAS-001 "Theo Discrepancy": Truth Class "Derived Operational", Owner "TheoService / RatingSlipService", Reconciliation "Compare materialized theo against `theo.ts` recalculation from slip inputs" | vocabulary, names impl. | `theo.ts`; "TheoService" (no such SRM context — grep of SRM returns none) | Acc | governance names `lib/theo.ts` as a *reconciliation reference* for the materialized theo — a third governed mention of the TS site (with DI-09, envelope gap 2) | ADR-041 D1: **retain**; MEAS-001 row: **implementation-specific / no longer architectural** and vocabulary-stale ("TheoService") · M |
| DI-75 | `ADR-021…:21` | idempotency header naming; lists `accrueOnClose` as impacted | control (transport) | HTTP header | Acc | — | **not relevant** · H |
| DI-76 | `ADR-015…:408` | "`rpc_accrue_on_close`: Self-injection added" | control | RPC | Acc | superseded by ADR-024 (`CLAUDE.md` "ADR-024 … supersedes spoofable self-injection") | **implementation-specific** · H |

### 1.11 SRM v4.27.0 (CANONICAL) — ownership and published surfaces

| ID | Anchor | Decision | Fixes | Names impl. | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|---|
| DI-59 | `SRM:376-378, :400-402, :426-428` | RatingSlipService owns `rating_slip` incl. `computed_theo_cents` ("Deterministic theo in cents … Set once at close, immutable"); "Does NOT Store: Reward balances or points (Loyalty is sole source of truth)" | ownership | column | A | — | **retain** · H |
| DI-60 | `SRM:455` | LoyaltyService "Canonical Stance: Loyalty is the sole source of truth for rewards. **RatingSlip stores telemetry only.**" | ownership, vocabulary | — | A | **C-3**: the SRM registers a *deterministic theo* column on the "telemetry only" side (DI-59) while the Loyalty side recomputes it — the SRM never says whether theo is "telemetry" or "reward" | **retain with clarified scope** · Phase 2 must define "telemetry" vs "reward" so that theo lands on one side · H |
| DI-61 | `SRM:436-441, :1170, :1188` | LoyaltyService consumes RatingSlipService "via `rating_slip_id` FK, telemetry DTOs"; rule "never by reaching into another service's tables directly" | control (cross-context) | — | A | the accrual RPC reads `rating_slip` rows in SQL `[prior: recon §2.2 — NOT RE-VERIFIED, accrual-core scope]`; whether a DB-level RPC counts as "reaching into tables" is undefined by the SRM | **retain with clarified scope** · the rule needs a stated position on RPC-internal reads · M |
| DI-62 | `SRM:477-490` | Loyalty contracts: `rpc_issue_mid_session_reward`, `rpc_snapshot_loyalty_liability`, `loyalty_outbox`; Visit Kind Filter `gaming_identified_rated` only | vocabulary (eligibility), contracts | RPCs | A | **`rpc_accrue_on_close` is absent from the SRM entirely** (grep `accrue` → no hit) | **retain** (eligibility) · the missing registration is a finding, not a decision · H |
| DI-63 | `SRM:1110` | Registered invariant: `computed_theo_cents` "Materialized at close by `rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit`. Immutable post-close." | timing, names 3 sites | 3 RPCs | Acc (registers what exists) | F3 `[prior: H-2 §2 — VERIFIED via SRM + migration :392, :554-562]` | **retain with clarified scope** · three writers of one "immutable" measurement, one of which writes a sentinel `0` · H |
| DI-64 | `SRM:282-334` (+ ADR-029) | PlayerTimelineService PLANNED; reads `loyalty_ledger` for `points_earned` | consumer | — | A | — | **not relevant** beyond consumer obligation · M |
| DI-65 | `SRM:870-932` | ShiftIntelligenceService has no loyalty dependency | — | — | — | the register's `loyalty_liability_shift_report` consumer (`REGISTER:152`) is therefore *not* this service — it is a report surface (downstream agent's scope) | **not relevant** · H |

### 1.12 SRL — Semantic Responsibility Layer (governance)

| ID | Anchor | Decision | Fixes | A/Acc | Conflicts | Disposition · reason · conf. |
|---|---|---|---|---|---|---|
| DI-78 | `SRL:132-134, :180-185` | Rule 1 "A term without an SRM owner is not canonical"; registry holds only SRL-TIA-001 | vocabulary | A | no loyalty SRL exists (grep `SRL-LOY`: none); "theo", "accrual basis", "balance" are unadmitted | **retain** · consequence: the target's vocabulary must go through §9.2 · H |
| DI-79 | `SRL:144-150` | Rule 4 "Consumers … may not recompute their meaning from raw fields unless the SRL record explicitly grants derivation authority"; Rule 5 "No authority upgrade by surface" | control | A | Loyalty recomputing theo from slip fields is Rule-4-shaped *if* theo is RatingSlip's meaning — which is C-3 | **retain** · H |
| DI-80 | `SRL:204-206` | §9.2 ADR-backed semantic amendment "when the term changes authority, formula, source predicate, result state, projection ownership" | control (admission path) | A | — | **retain** · the Phase 5 owner decision is a §9.2 act and an FIB §8.3(1) gate · H |

### 1.13 Propagation register (candidate dispositions — not decisions)

| ID | Anchor | Recorded disposition | Standing | Note |
|---|---|---|---|---|
| DI-55 | `REGISTER.yaml:140` | `producer_accrual` current `rpc_accrue_on_close` → canonical `ledger+outbox_same_txn`, disposition `emit_outbox_same_txn`, S4 | candidate | presumes the mint site stays the producer (site-first framing) |
| DI-56 | `:146-147` | `loyalty_ledger` status `canonical`; `loyalty_balance_cache` status `aggregate_split_brain`, disposition `derive_or_govern_projection` | candidate | consistent with DI-05 partial supersession |
| DI-57 | `:162, :186` | `seam_rs_close_accrual` status `boundary_violation`, transaction boundary `NOT_ATOMIC_fire_and_forget`, certification `failing` | candidate observation | Class B anchor (`use-close-with-financial.ts:131-145`) NOT RE-VERIFIED here (upstream/downstream scope) |
| DI-58 | `:81, :218-232` | rating_slip escalation "B_leaning_C": is the unsafe client fan-out loyalty-specific or general across finance+telemetry+loyalty? | open question | maps to FIB §18 "requires a new system-wide propagation architecture" — a stop condition if the answer is C |

### 1.14 Canonization strategy (Proposed 2026-06-21 — proposal, not governance)

| ID | Anchor | Proposed decision | Overlaps / conflicts | Standing for Phase 2 |
|---|---|---|---|---|
| DI-48 | `STRATEGY:54-67` | §3.1 canonical facts: point movement = `loyalty_ledger`; balance = projection; accrual result = "Settled ledger entry created by the accrual boundary"; open-session value = "Mutable live estimate"; propagation = "Canonical loyalty outbox path" | agrees with DI-05 (ledger), DI-12; leaves "the accrual boundary" unnamed — helpfully site-agnostic | input |
| DI-49 | `:69-85` | §3.2 four temporal postures (`event_time_pinned`, `as_of_date_versioned`, `live_estimate`, `current_operational_state`); "A value must not silently move between these postures" | no governed equivalent exists; ADR-054's label set is financial | input (vocabulary candidate) |
| DI-50 | `:87-105` | §3.3 one owner per derived value; surfaces may not compute point cost, recompute balance, combine historical amount with live rate | restates SRL Rules 4–5 | input |
| DI-51 | `:142-152` | §6 ten required decisions (ledger authority; balance as projection; liability as dated projection; open-session estimate; immutability; compensating corrections; server-owned redemption; fate of mid-session; fate of `current_balance`; vocabularies) | **none decided since** (no ADR ≥ 2026-06-21 touches them); §8 exit gate never closed | the unanswered list is itself evidence of "authority insufficiently explicit" (FIB §13) |
| DI-52 | `:409-454` | §25–26 `LiveRewardEstimateDTO` vs `SettledLoyaltyMovementDTO`; "At close: pin all accrual inputs; create one settled ledger entry" | agrees with DI-08/DI-12 | input |
| DI-53 | `:584-616` | §35 loyalty event classification must not reuse `ledger|operational`; labels need ADR approval | guards against extending DI-31 by inference | input |
| DI-54 | `:320-346` | §18 `balance = SUM(loyalty_ledger.points_delta)`, "No independently authored balance"; §20 seven conditions for keeping `current_balance` as a governed projection | **C-4** with DI-05/DI-23/DI-69 | input (downstream; balance is adjacent, not accrual) |

---

## 2. Decision conflicts

Pairs that cannot both hold, or hold only under a reading not written down.

| # | Decisions | Conflict | Unwritten reading that would reconcile them | Load-bearing for the target? |
|---|---|---|---|---|
| **C-1** | DI-06 + DI-13 (ADR-019: "DB computes theo → points" *at accrual*) vs DI-21 + DI-24 (ADR-039: theo materialized *at close*, and measurement artifacts are "derived, not authoritative") | Two ratified timings for one evaluation; ADR-039's own D1 §5 denies authority to the close-time value that the H-2 analysis proposed as owner, while ADR-019 never says theo is Loyalty's meaning | "ADR-039's column is a measurement *copy*; ADR-019's accrual evaluation is the *basis*" — or the reverse — neither is written; the envelope records D3 `implemented` at close / `bypassed` at accrual (B-verified) | **Yes** — this is the FIB §3 governing question in ADR form |
| C-2 | DI-07 (`round`) vs DI-68 D3/D4 (`floor` in snapshot, honoured at accrual) | Rounding rule differs; ADR-019 D1 was never amended | "the snapshot's `rounding_policy` supersedes D1's literal" — stated only in the wiring note (`:122`) | Minor; must be recorded in the disposition matrix |
| C-3 | DI-59/DI-63 (SRM: deterministic theo column under RatingSlipService) vs DI-60 (SRM: "RatingSlip stores telemetry only; Loyalty is sole source of truth for rewards") | The SRM does not say whether theo is telemetry or reward; it registers theo on the telemetry side and omits the RPC that recomputes it on the reward side | "theo is a measurement fact published by RatingSlip; points are the reward fact" — the FIB §5 hypothesis, unratified | **Yes** — Phase 2 responsibility model must settle it |
| C-4 | DI-05 (cache) + DI-23 (liability from `SUM(player_loyalty.balance)`) + DI-69 (cache as redemption guard, ratified) vs DI-54 / envelope `inv-ledger-balance-conservation` ("ledger is the sole balance authority") | Three ratified decisions make the cached balance load-bearing; the invariant the envelope carries says only the ledger is authoritative | "the cache is a governed projection" (strategy §20 seven conditions) — none of the conditions is ratified | Adjacent (balance is downstream of accrual); flag, do not resolve here |
| C-5 | DI-71 (ADR-049 Proposed: composite close+accrual behind one server-side command) vs DI-36 (ADR-054 C2 no direct cross-domain writes; SRM `:1188`) | A single command that writes both `rating_slip` and `loyalty_ledger` is a command-level cross-context write; ADR-049 concedes this needs a new SRM concept | "command ownership ≠ table ownership" — ADR-049 names it, nobody has ratified it | **Yes, if** the target makes close-and-accrue one obligation (envelope `inv-durable-close-to-accrual-obligation`) |
| C-6 | DI-24 (ADR-039 D3 text: set once, CHECK) vs the implemented `0`-on-missing-snapshot posture (DA P1-2, migration comment) vs DI-70 (stale slips written `0` = "no meaningful theo") | Governance text has no failure posture; implementation encodes two meanings of `0` (unknown / abandoned) under one value | "0 means abandoned-or-unknown and accrual must not mint on it" — ADR-068 R1 proposes it; unratified | **Yes** — a FIB §18 "two meanings sharing one label" candidate (§5) |
| C-7 | DI-09 (`lib/theo.ts` "reference only") + DI-16 (golden fixtures required) vs DI-74 (MEAS-001 uses `theo.ts` recalculation as the *reconciliation path* for the materialized theo) | A "reference-only" surface is simultaneously the governed reconciliation oracle for the SQL value, with no golden vectors binding them (envelope gap 2) | "TS is the oracle, SQL is the authority" — unwritten and circular | Medium — decides whether a TS theo evaluation survives at all |
| C-8 | DI-15 (ADR-019 reason enum) vs DI-53/strategy §29 (different reason names) | Vocabulary proposal contradicts ratified enum without an SRL record | none | Minor; vocabulary belongs to §9.2 |

---

## 3. Decisions that name a specific implementation site as authority or as the locus of a meaning (FIB §3 warning list)

| ID | Site named | How it is named | Why §3 cares |
|---|---|---|---|
| DI-06 / DI-13 | `rpc_accrue_on_close` ("DB", then the RPC sketch) | as the place theo→points is computed and minted | pre-selects the mint site as a theo evaluator |
| DI-09 / DI-74 | `lib/theo.ts` | "reference only" (ADR-019) and "reconciliation path" (MEAS-001) | two governed roles for one TS file, neither bound by a control; in the tree it has one dashboard importer and no test (§4.3) |
| DI-22 / DI-24 / DI-63 | `rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit` → `rating_slip.computed_theo_cents` | as the writers of an "immutable" theo | pre-selects the close site as a theo evaluator; three writers, one column |
| DI-22 / DI-47c | `calculate_theo_from_snapshot` | as *the* formula | single-formula-owner is uncontested; it is the *value* that is contested (H-2 §3.3, VERIFIED) |
| DI-08 | `rating_slip.policy_snapshot->'loyalty'` | as canonical policy input | a column, not a computation site — the one site-naming that reads as pure architecture |
| DI-66 | `game_settings.points_conversion_rate`, `loyalty_valuation_policy.cents_per_point` | as the only conversion-rate sources | policy of record; compatible with DI-08 under the record/pin reading |
| DI-69 | `player_loyalty.current_balance` (`UPDATE … WHERE current_balance >= p_amount`) | as the redemption guard | makes a cache load-bearing (C-4) |
| DI-12 / DI-62 | `evaluate_mid_session_reward_policy` (ADR-019), `rpc_issue_mid_session_reward` (SRM) | as suggestion helper / as minting contract | two names, two postures, fate undecided (DI-51 item 8) |
| DI-71 | `handleMovePlayer`, `handleCloseSession` (hooks) | as smells to be replaced by a server command | names client sites as the *problem*, not as authority — the only site-naming that points away from a site |

---

## 4. Cross-reference: prior claims marked against the ADR text

### 4.1 e3 pre-ADR reconnaissance §5 "prior decisions that already lean" (`E3-PRE-ADR-RECONNAISSANCE.md:77-82`)

| Claim | Mark | Evidence |
|---|---|---|
| ADR-039 D3 at `:44, :199`: "`computed_theo_cents` materialized on `rating_slip` at close time (prerequisite for theo discrepancy measurement)" | **VERIFIED 2026-09-17** | `ADR-039…:44`, `:199-203` |
| "Status: Approved (conditional) — Approval Condition 3 holds it below Accepted until SRM registration" | **STALE (differs: SRM registration exists at `SRM:1095-1113`, `computed_theo_cents` registered `:1110`; only the ADR status line `:4` was never advanced — see GF-001)** | `SRM:1095-1113`; `ADR-039…:4, :351` |
| "The graph records this as `frozen_decision_conflict`: implemented at close and bypassed at accrual" | **VERIFIED 2026-09-17** (envelope `governance_state.governing_decisions[0].implementation_posture` = `implemented` @ `20260307114918…:114-124`, `bypassed` @ `20260318131945…:270-276`) | `e3-sgsl-envelope-at-freeze.json` |
| "ADR-019 D1/D2 … deterministic accrual from `policy_snapshot.loyalty` as the canonical *policy* source. This decided the snapshot, not the theo owner." | **VERIFIED with nuance**: D2 decides the snapshot (`:47-59`); but Path 1 `:33` does bind theo *computation* to the accrual step ("DB computes theo → points"), so ADR-019 is not silent on *where* theo is evaluated, only on *whose meaning* it is | `ADR-019…:33, :47-59` |
| "RCA §7.1: a single named owner per derived fact … declared and subordinated" | **NOT RE-VERIFIED (RCA not in this agent's source set)**; the quoted control text is VERIFIED as carried by the envelope `control_coverage[0].required_controls[0]` | envelope |
| "The Steward refused to name a site; routed to ADR" | **VERIFIED** for the envelope (`permitted_sdlc_routes[0] = ADR`; `authoritative_site = null`); the ruling YAML itself NOT RE-VERIFIED (governed-intent agent scope) | envelope |

### 4.2 H-2 candidate analysis §2 "facts every candidate must answer to" (`H-2-AUTHORITY-CANDIDATE-ANALYSIS.md:30-44`)

| Fact | Mark | Evidence |
|---|---|---|
| F1 precision (close stores `GREATEST((theo×100)::bigint,0)`; mint full numeric) | **NOT RE-VERIFIED in full** (accrual-core scope); the close assignment `computed_theo_cents = v_computed_theo_cents` is VERIFIED at `20260307114918…:137` | migration |
| F2 failure posture (close defaults `0`; mint raises `LOYALTY_SNAPSHOT_MISSING`) | **VERIFIED 2026-09-17** | `20260307114918…:123` ("Defaulting to 0 preserves write-path availability but can mask data-quality issues"); `20260318131945…:263` |
| F3 other close paths write theo (`rpc_move_player`; stale slips `0`) | **VERIFIED** | `20260307114918…:392`, `:554-562`; `SRM:1110` |
| F4 different transactions / roles / times | **NOT RE-VERIFIED (callers are Class B; recon agents)** | — |
| F5 permanence + idempotency per slip | **NOT RE-VERIFIED (accrual-core scope)** | — |
| F6 `chk_closed_slip_has_theo` is `NOT VALID` | **VERIFIED via SRM** (`SRM:402`); migration `:657-663` not read | SRM |
| F7 ADR-039 `approved_conditional`; D3 does not state accrual must consume | **VERIFIED** (`ADR-039…:4, :199-213` contain no accrual clause) — Approval Condition 3 part STALE as in §4.1 | ADR-039 |
| F8 edge `e3`: loyalty-service consumes rating-slip-service | **VERIFIED** (envelope `affected_edges[0]`: from `loyalty-service` to `rating-slip-service`, type `consumes`; and `SRM:440, :1170`) | envelope, SRM |
| §3.1 "Owning context: RatingSlipService (ADR-039 schema table assigns the column to it)" | **VERIFIED** (`ADR-039…:76`; `SRM:1110`) | |
| §3.2 "SRL Rule 4 … makes B require an explicit derivation grant" | **VERIFIED** (`SRL:144-146`) | |
| ADR-068 `:59` "The observation that both sites exist is ratified (RCA, 2026-08-12)" | **VERIFIED** (envelope `observation_status: ratified`, `provenance: …RCA.md#§5/§7`) | envelope |
| H-2 §3.3 "the formula is already single-owned; every divergence sits outside the formula" | **VERIFIED as a governance statement** (DI-07, DI-47c); B-level (both RPCs call the function) NOT RE-VERIFIED | |

### 4.3 Named TypeScript sites — existence and callers (GitNexus, per amended brief rule 6; Class B cross-check)

Index commit `6b8d9372`, 9 commits behind HEAD, all 9 printing-only (coordinator-verified). Every result below returned `epistemic=lower-bound` with `causes` all zero and boundaries "scope-extraction completeness not recorded" — so each is closed with a worktree grep.

| Site named by a decision | GitNexus | Worktree closure | Reading |
|---|---|---|---|
| `lib/theo.ts` `calculateTheo` (DI-09, DI-74) | `[gitnexus: context("calculateTheo") — 1 incoming (`calculateTheoFromDuration`, same file), epistemic=lower-bound]` | `grep -rln "lib/theo"` over `app components hooks services lib` (non-test) → **one** importer: `services/player360-dashboard/crud.ts:21` imports `calculateTheoFromDuration`, used at `:242`. **Zero** test files import `lib/theo` (the ADR-019 `:251` golden-fixture control has no test) | The "reference-only" site (DI-09) has exactly one production consumer — a Player 360 *dashboard* read path — and no fixture binding it to SQL. That consumer is a downstream-agent surface; recorded here only because ADR-019 names the file. |
| `lib/theo.ts` `calculatePointsFromTheo` | `1 incoming (`calculateSessionRewards`, same file), epistemic=lower-bound` | covered by the same grep: no external importer | A TS points formula exists with no production caller outside its own file. |
| `lib/theo.ts` `calculateSessionRewards` | `0 incoming, epistemic=lower-bound` | same grep: no importer | Dead in the index and in the worktree grep (subject to the lower-bound caveat). |
| `handleMovePlayer`, `handleCloseSession` (ADR-049, DI-71) | ambiguous: 4 symbols each; the ADR's referent is `components/modals/rating-slip/rating-slip-modal.tsx:304` / `:326` (others: pit-panels, pit-dashboard, dev preview) | not needed for existence | The sites ADR-049 names as *smells* exist; their call chains are the upstream/downstream agents' scope. |
| `accrueOnClose` (`services/loyalty/http.ts:59-67`; recon §3) | `[gitnexus: context("accrueOnClose") — 3 incoming: hooks/loyalty/use-loyalty-mutations.ts mutationFn; hooks/rating-slip-modal/use-close-with-financial.ts mutationFn; hooks/rating-slip-modal/use-move-player.ts onSuccess; epistemic=lower-bound]` | `.rpc('rpc_accrue_on_close')` boundary: `services/loyalty/crud.ts:217` (+ two integration tests); `.rpc('rpc_close_rating_slip')`: `services/rating-slip/crud.ts:289` | e3 recon §3 caller list **VERIFIED 2026-09-17** (three hooks, one crud boundary each). Confirms recon's structural fact that close and accrual are separately initiated from the client — the governed-intent side of C-5. |

### 4.4 What the H-2 analysis did **not** surface (new here)

- ADR-039 **D1 §5** ("derived, not authoritative", `:61`) applies to Artifact 1 by the ADR's own table; Candidate A therefore proposed as accrual authority a value its governing ADR classifies as non-authoritative. Neither H-2 nor ADR-068 cites `:61`.
- The SRM never registers `rpc_accrue_on_close`; the "mint site" is governed only by ADR-019's illustrative contract (`:142` "naming is illustrative").
- MEAS-001 names `theo.ts` as the reconciliation oracle (DI-74) — a third governed role for the TS site.

---

## 5. Provisional classification table (FIB §9 taxonomy, applied to the *decisions* as the brief instructs; surface classification is the recon agents' job)

| Decision(s) | Class of the thing the decision governs | Architecture vs accommodation | Reason | Prior-doc cross-ref |
|---|---|---|---|---|
| DI-01, DI-02, DI-04, DI-62 (eligibility) | control / verification surface | A | eligibility is a gate on the producer, site-independent | ADR-014 ↔ SRM visit_kind VERIFIED |
| DI-08, DI-66, DI-68 (policy inputs) | authoritative producer (of *policy*, not of theo) | A | policy-of-record + pinned copy at slip start | recon §4 row 4 |
| DI-07, DI-47c, DI-16 (formula, golden vectors) | subordinate computation + control | A | single formula, unbound TS twin | envelope gap 2 |
| DI-06, DI-13 (accrual computes theo) | **unknown — requires adjudication** | Acc | names a site as evaluator without stating whose meaning theo is | C-1 |
| DI-21, DI-22, DI-24, DI-63 (close-time theo column) | **unknown — requires adjudication** (ADR-039 says *projection/measurement*; H-2 proposed *authoritative producer*) | A/Acc (immutability A; O(n) rationale Acc) | the ADR's own text places it on the "derived" side | C-1, C-6 |
| DI-05 (ledger), DI-11, DI-15, DI-30 | authoritative producer (accrual fact) + controls + vocabulary | A | append-only, once-per-slip, actor-derived | envelope `inv-ledger-balance-conservation` (ledger as authority) |
| DI-05 (cache), DI-23, DI-69 (balance) | projection **or** legacy / obsolete — requires adjudication | Acc | three ratified decisions lean on the cache; one invariant denies it | C-4; register `loyalty_balance_cache` |
| DI-09, DI-74 (`lib/theo.ts`) | presentation-only surface **or** control / verification surface — requires adjudication | Acc | "reference" and "reconciliation oracle" are different classes | C-7; E-01 |
| DI-12, DI-52 (mid-session / live estimate) | presentation-only surface (estimate) — with an unresolved minting contract | A (estimate ≠ settled) | strategy §27 fate open | DI-51 item 8 |
| DI-25, DI-26, DI-35, DI-79 (consumers) | consumer | A | render, never re-derive | SRL Rule 4/5 |
| DI-34, DI-36, DI-55 (propagation) | control / verification surface (pattern) | A | precedent for loyalty, not obligation | strategy §34–35 |
| DI-70, DI-71 (rollover close; composite command) | control (timing) | A/Acc | rules stand; their accrual consequence unwritten | C-5, C-6 |
| DI-17, DI-31–33, DI-37–42, DI-64–65, DI-72, DI-75 | not adjacent | — | outside FIB §4.10 | — |
| DI-43–46, DI-78, DI-80 (harness/SRL process) | control (who may decide) | A (governance) | fix the *procedure* for Phase 5–6, not the architecture | ADR-065 invariant |

---

## 6. Stop-condition / hard-gate sightings (FIB §18, §8.3)

Reported, not acted on (brief rule 4: the coordinator halts).

| # | Sighting | FIB clause | Assessment |
|---|---|---|---|
| S-1 | The value `computed_theo_cents = 0` carries two governed meanings: "unknown/malformed snapshot" (DA P1-2, migration `:123`) and "abandoned, no meaningful theo" (stale close, `:554-562`; ADR-026 rollover) — and ADR-039's text carries neither | §18 "discovers two genuinely different meanings currently sharing one label" | **Candidate stop condition.** Not yet confirmed as load-bearing for a consumer (accrual never reads the column today, per recon §2.2, NOT RE-VERIFIED). Becomes a real stop only if a target candidate consumes the column without splitting the meanings. Coordinator to watch. |
| S-2 | Naming an accrual theo owner is a change of constitutional semantic authority (ADR-065 §2.3, ADR-067 §1.5, SRL §9.2) | §8.3 item 1 | **Expected hard gate at Phase 6**, not a Phase 1 stop. Recorded so no Phase 2–5 artifact "assigns" an owner. |
| S-3 | If the target makes close-and-accrue one durable obligation via a cross-context command (DI-71) it changes the SRM cross-context rule (`SRM:1188`) and touches ADR-054 C2 by analogy | §8.3 item 4 "change a system-wide boundary" | Conditional; only if that candidate survives Phase 4. |
| S-4 | Register question DI-58: is the client fan-out loyalty-specific (B) or general (C)? If C, loyalty propagation needs a system-wide answer | §18 "requires a new system-wide propagation architecture" | Conditional; depends on downstream recon. |
| S-5 | Rounding (`floor`), theo defaults (`house_edge 1.5`, `dph 70`), precision (cents vs numeric), and abandoned-slip theo are business-policy choices with no product-intent record beyond a wiring note | §18 "requires inventing business policy not present in governance" | Low risk if the target *preserves* the pinned-snapshot rule (DI-08) and states the policy as "as pinned"; becomes a stop if a candidate must pick a new rounding/precision/abandonment policy. |

No §8.3 gate is triggered by this inventory itself.

---

## 7. Observations and questions for Phase 2 (questions only)

1. **C-1 framing.** Given ADR-039 D1 §5 classifies `computed_theo_cents` as "derived, not authoritative", is the right Phase 2 question "which of two sites owns theo?" or "is theo a *measurement fact* (FIB §4.5) that RatingSlip publishes, with materialization being one implementation of publishing?" What would make theo *not* a measurement fact?
2. **C-3 vocabulary.** What does the SRM's "telemetry only" include? If theo is telemetry, why does Loyalty recompute it; if theo is reward, why does the SRM register it under RatingSlipService and omit the accrual RPC?
3. **Timing.** ADR-019 says accrual is *triggered by* close (DI-06); nothing ratified says it *happens in* close. Is the FIB §5 hypothesis' "one canonical measurement fact → Loyalty" satisfied by an *event* (close published), a *column* (materialized), or a *call* (close invokes accrual)? Which of these does ADR-054's outbox discipline already answer for finance, and does the answer transfer?
4. **Failure posture (S-1).** Should "theo could not be determined" be representable separately from "theo is zero" in whatever fact crosses `e3`? Which consumers today would see a difference? (downstream agent)
5. **Stale / abandoned slips (DI-70).** Does a gaming-day-rollover close *produce an accrual obligation*? No decision says. Is "abandoned" a RatingSlip state or a Loyalty eligibility outcome?
6. **`lib/theo.ts` (C-7).** Is a TypeScript theo evaluation architecturally a *presentation estimate* (DI-12 shape), a *verification oracle* (DI-16/DI-74), or obsolete? The three governed mentions disagree.
7. **Rounding/precision (C-2, ADR-068 R2).** Is "points = f(theo as pinned-policy-rounded)" a Loyalty meaning applied to a RatingSlip fact, and if so does the precision of the crossing fact belong to the producer or the consumer?
8. **Actor of the accrual fact (DI-30).** If accrual becomes a server-side consequence of close, whose `staff_id` is on the ledger row, and does ADR-040 Category A still describe it?
9. **Balance (C-4) — adjacent, not accrual.** Should Phase 2 declare balance out of scope (FIB §4.4 "loyalty accrual … MUST NOT silently include … reporting reconstruction") and merely record the consumer obligation, or is `player_loyalty.current_balance` inside "one durable accrual fact → propagation"?
10. **Unregistered producer.** The SRM registers three writers of the measurement column and zero for the accrual RPC. Is that omission a registration lapse or evidence that the accrual RPC was never considered a published contract?
11. **Strategy §6 (DI-51).** Ten decisions were declared "required" in June and none has been ratified; which of the ten are inside FIB §4.10 adjacency (items 1, 4, 5, 8, 10) and which are explicitly out (2, 3, 6, 7, 9)?
12. **ADR-065 scoped authority (DI-44).** Would a target with two *scoped* theo meanings (measurement scope, accrual scope) be a legitimate partition or the "persist both rather than unify" tell the RCA warns about? What evidence would distinguish them?

## Not covered

- Service-layer callers, hooks, routes, tests, and the RCA/diagnosis/audit documents' internals (Class B; recon agents' scope). Where a governed claim depended on them I marked NOT RE-VERIFIED.
- ADR-024_DECISIONS.md content (grep for `loyal|accru` returned nothing; ADR-040 restates INV-8).
- The Steward ruling YAML and the live `semantic_mediation` run (governed-intent agent).
- ADR-057 beyond D1/D2; ADR-058–061 (TIA canon) — no loyalty hits in the corpus grep.
