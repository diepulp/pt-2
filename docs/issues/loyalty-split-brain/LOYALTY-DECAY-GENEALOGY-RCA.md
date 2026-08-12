# LoyaltyService Decay Genealogy & Root-Cause Analysis

> **Question:** By what sequence of development decisions, implementation shortcuts, missing controls, and later additions did a thoroughly-designed bounded context lose its coherence and metastasize into split-brain entropy?
> **Status:** Forensic investigation — **RATIFIED as investigation findings, 2026-08-12, Vladimir Ivanov (human, sole maintainer).** Scope: LoyaltyService alone. See the Ratification Record immediately below for what that ratification does and does not cover.
> **Date:** 2026-07-17
> **Method:** 4 parallel evidence agents — (1) as-designed baseline, (2) migration decision-timeline, (3) fracture→origin mapping with decay-mechanism frequency, (4) deep root-cause on two fractures — reconciled against the known fracture register (`SPLIT-BRAIN-DIAGNOSIS-loyalty.md` L-01..L-15, accrual audit L-16..L-21, consolidation review M1..M5) and the org-graph encoding (`D3LT-ORGANISM-GRAPH-v0.yaml` f-1/f-2).
> **Evidence:** `supabase/migrations/`, `lib/theo.ts`, the close hooks, `docs/10-prd/_archive/PRD-004-loyalty-service.md`, `docs/00-vision/LoyaltyService_Points_Policy_PT-2.md`, git history.

---

## Ratification Record (2026-08-12)

**Ratified by:** Vladimir Ivanov — human, sole maintainer.
**Date:** 2026-08-12.
**Basis:** reviewed **as-is**, on the base arc's precedent, without re-running the investigation. The findings ratified below are independently corroborated by `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (fracture register L-01…L-15) and by the specific migration line-ranges this document cites as evidence, each confirmed present on disk.

**What is ratified — findings as *observations* (ADR-065 `observation_status`):**

1. **§5 root cause** — *point-of-need authority accretion under a missing-control substrate* — is ratified as the investigation's finding on how LoyaltyService lost coherence.
2. **§7 missing-control class**, including the per-invariant control gaps, is ratified as the investigation's finding on which controls are absent. EXEC-094 WS1 binds these gaps to `inv-one-theo-authority`, `inv-durable-close-to-accrual-obligation`, and `inv-ledger-balance-conservation` by path + anchor.
3. **The implemented-but-bypassed posture of the accrual path** is ratified as an observation, evidenced at two distinct code locations recorded in this document's evidence appendix:
   - `implemented` — `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:114-124` (materializes `computed_theo_cents` at slip close)
   - `bypassed` — `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276` (the mint RPC independently recomputes theo via `calculate_theo_from_snapshot` rather than consuming the materialized value)

**What is expressly NOT ratified — the ADR-065 firewall:**

This ratification establishes **what was observed**, never **who owns the meaning** or **what the architecture should be**. Specifically, it does **not**:

- assign or ratify an `authoritative_site` for the theo/accrual meaning — that authority remains **contested**, `authoritative_site` stays **null**, and resolving it is reserved to a future human ADR (D-3 / FIB §11);
- convert any observation into an authority decision. `observation_status: ratified` and `authority_status: contested` are independent dimensions (ADR-065), and this record sets only the former;
- ratify any remediation, migration, or design proposal this document may suggest;
- extend beyond LoyaltyService.

**Why this scope bound matters:** EXEC-094 WS1 hardcodes `governance_binding.authority_site.observation_status: ratified` onto the real `e3` edge, sourced from this document. That literal value is authorable **only** because this record exists — and it is truthful **only** because the ratification is bounded to observation. A broader reading of this record would breach the represent-vs-decide firewall the exemplar exists to demonstrate.

**Closes:** DA-EXEC-094 VER-2 (this document previously carried zero occurrences of "ratif" while PRD-094 AC-1/AC-2 described it as a "human-ratified investigation finding" — that description is now accurate, and bounded).

---

## 0. The answer in one paragraph

LoyaltyService did not fail from a bad design — it failed from an **unenforced** one. At birth it was coherent about the thing it truly owned (an append-only ledger, protected by real controls) and merely *hopeful* about everything derived from it (the balance, the theo, the settlement), each protected only by prose. Over eight months, every new pressure — instant UI, deterministic minting, queryable analytics, close-must-not-block — was answered by **adding a second place to compute or settle the fact**, and the standing deferral each time was *reconcile it back to the owner*. Because no conserving invariant (constraint, trigger, fitness function, contract test) was ever placed across the sites, nothing forced the copies to agree or made their disagreement visible. The disease was **born as design-gaps** (reversal model, gaming-day, fact-class, SRL bindings, cross-context write ownership all unspecified) and **grew by shortcut + duplication** (default-to-zero, inline theo copies, fire-and-forget settlement, cache beside ledger), none pruned because there was no gate to catch them. The root cause is not any single fracture; it is **point-of-need authority accretion under a missing-control substrate** — the organism grew a second mouth at every point of need without ever deciding which mouth swallows.

---

## 1. The yardstick — what coherence actually existed at birth (Dec 2025, PRD-004)

The design was **narrower and more honest than its later reputation.** At genesis LoyaltyService owned exactly **three** tables — `player_loyalty`, `loyalty_ledger`, `loyalty_outbox` (`SERVICE_RESPONSIBILITY_MATRIX.md:451` is the *accreted present-state* list of 13, not the founding set). Valuation policy, liability snapshots, and the reward/promo catalog were **not part of the founding authority model** — they arrived via ADR-039 (Mar 2026) and PRD-052/053.

**What was coherent *and enforced* (the load-bearing beams):**
- Append-only ledger — RLS `deny_update`/`deny_delete` (`20251213003000_prd004_loyalty_service_schema.sql:224-236`).
- One base-accrual per slip — partial unique index `ux_loyalty_ledger_base_accrual` (`…schema.sql:117-119`).
- Casino isolation — Pattern-C RLS on every policy.
- **A single shared theo formula** — both the mint (`…rpcs.sql:165`) and the preview (`:810`) called the *same* `calculate_theo_from_snapshot`. Estimate and settlement were unified **by construction**.

**What was coherent in prose but *never enforced in code* (the fatal gap):**
- `current_balance = SUM(loyalty_ledger.points_delta)` — asserted in the vision doc (`LoyaltyService_Points_Policy_PT-2.md:383`), the PRD DoD, and a schema comment (`…schema.sql:174-175`), but protected by **nothing** — no trigger, no CHECK, no generated column. The only artifact was an on-demand materialized view for *drift detection* (`…schema.sql:303-314`), which was itself never wired (→ L-04). **The core "single source of truth" claim was, from day one, guarded only by the discipline of five RPCs voluntarily doing the right thing.**

**Latent seams present at birth (not later damage):**
1. Theo *inputs* (`house_edge`, `points_conversion_rate`) were delegated to a snapshot **owned by RatingSlip**, with no contract on who guarantees it is populated or correct — downgraded to a "Risk" with an aspirational mitigation (`PRD-004:224`).
2. Estimate-vs-settlement unity was **coincidental** (both happened to call one function), never pinned by a contract test.
3. Silent input-defaulting (`COALESCE house_edge→0`, `decisions_per_hour→60`, `…rpcs.sql:32-33`) **contradicted** the stated "require snapshot completeness" guardrail.
4. SRM vocabulary (`balance`, `points_earned`) never matched the actual schema (`current_balance`, `points_delta`) — a documentation split-brain baked in at genesis.

> **Conclusion of the baseline:** the design was *coherent about the ledger and incoherent about everything derived from it.* Every later balance/theo/settlement divergence is **decay of an unenforced assumption**, not the breaking of a working control.

---

## 2. The genealogy — five inflections where coherence was lost

Every migration is a dated decision. The decay is legible as a timeline (full table in the evidence appendix). Five moments actually lost coherence:

| # | When | Decision | Mechanism |
|---|---|---|---|
| **I-1 — Theo forks into two languages** | TS `lib/theo.ts` (2025-11-26, PRD-001) → SQL `calculate_theo_from_snapshot` (2025-12-13, PRD-004) | The formula was **re-implemented** in PL/pgSQL 17 days after it existed in TS, instead of designating one canonical. Two theos, drifting independently thereafter. | DUPLICATION |
| **I-2 — The `house_edge` unit is never contracted** | `game_settings.house_edge` added unit-agnostic (2025-11-26); formula hard-codes "÷100 = percentage"; seed data supplies decimals → 0 points (ISSUE-47B1DFF1). | The fix `20251231160008` patched the **data** (×100) and rewrote snapshots but introduced **no unit contract and no single normalization point**. `rpc_move_player` still carries `0.015` vs `1.5` in one file. | SHORTCUT + MISSING-CONTROL |
| **I-3 — Three snapshot constructors diverge and never re-converge** | `rpc_start_rating_slip` (A), `rpc_move_player` (B), `rpc_resolve_current_slip_context` (C), 2025-12→2026-01 | Each builds `policy_snapshot.loyalty` independently. When `20260318131945` added `rounding_policy` and bumped to `loyalty_points_v2`, **only Constructor A was updated**; B and C froze at `v1`. Same closed slip carries a different snapshot shape depending on which RPC created it. | DUPLICATION |
| **I-4 — Materialization without consumption** | ADR-039 materializes `computed_theo_cents` at close (2026-03-07, `114918`); `rpc_accrue_on_close` rewritten 11 days later (`20260318131945:270`) **still recomputes theo** | Close was the natural "freeze the one theo" moment — ADR-039 froze it **for analytics** and left the mint path recomputing. The wire between the stored theo and the minted theo was **never connected.** | LATER-ADDITION + MISSING-CONTROL |
| **I-5 — Two conversion constants both named "point value"** | Accrual `points_conversion_rate` (=10.0, PRD-004) vs liability `cents_per_point` (=2, ADR-039 `114452`); PRD-053 "point-conversion-**canonicalization**" (2026-03-20) | The migration literally titled *canonicalization* **seeded a second policy table instead of reconciling the two rates** — cementing the valuation/accrual split rather than closing it. | LATER-ADDITION + DUPLICATION |

**Ancillary:** `loyalty_outbox` was created by Finance (2025-11-09), dropped in the PRD-004 greenfield reset (2025-12-13), restored under PRD-028 (2026-02-06) because promo RPCs write it — and **never given a consumer/relay**. The full claim/relay/ack stack built in Wave 2 targets `finance_outbox` **only**, proving the pattern was solvable and loyalty was simply never wired.

---

## 3. The pattern, quantified — decay-mechanism frequency across 28 fractures

| Mechanism | Count | Role |
|---|---|---|
| **MISSING-CONTROL** | **~20** | The **substrate.** It is the "why-uncaught" for nearly every fracture: an invariant asserted in prose with no constraint/trigger/test/fitness-function enforcing it. Loyalty's *only* real DB guards are the ledger's `deny_update/deny_delete` and a CHECK that validates a JSON key *exists* but not its contents. |
| **SHORTCUT** | **16** | **Origin engine #1.** Deliberate expedients: default-to-zero, inline theo copy, fire-and-forget accrual with swallowed `.catch`, un-locked `+=`, spoofable staff param, DDL-only detector never wired, random idempotency key. |
| **DUPLICATION** | **14** | **Origin engine #2.** A second computation/vocabulary added without retiring the first: cache beside ledger, a 2nd reason vocabulary, 3 snapshot constructors, forked estimate theo, a 5th materialized theo, two issuance models, `redeem`/`redemption`. |
| **DESIGN-GAP** | **9** | **Born at genesis** (PRD-004): reversal model, gaming_day, fact-class, SRL bindings, cross-context write ownership — all shipped unspecified. |
| **LATER-ADDITION** | **5** | **The ADR-039 signature.** Low-frequency, *high-concentration*: L-01/L-02/M1 all trace to the same migration cluster (`20260307114435/114918/115101`) — a feature bolted on months after the core loop that failed to inherit the pin-at-event discipline. These are the only **S4, already-load-bearing** fractures. |
| **CROSS-CONTEXT-LEAK** | **3–4** | Low-frequency, high-severity, hardest to fix (crosses SRM ownership): L-06 (Finance created Loyalty's outbox), M2 (Recognition/PRD-051 writes Loyalty's ledger+cache), the f-1 seam. |

**Reading:** the disease is **born as design-gaps and grows by shortcut + duplication, over a universal missing-control vacuum.** MISSING-CONTROL is why nothing was ever pruned; SHORTCUT + DUPLICATION are what kept getting added; DESIGN-GAP is the genesis condition; LATER-ADDITION + CROSS-CONTEXT-LEAK are low-count but account for the highest-severity, load-bearing fractures.

---

## 4. Two fractures, one disease — deep RCA

### Fracture A — Theo computation split-brain (a *spatial* split)

Theo is produced in **four independent sites** that can diverge in precision, rounding, and time-of-evaluation:

| Site | Born | Purpose | Consumer |
|---|---|---|---|
| `lib/theo.ts` (TS) | 2025-11-26 | instant UI preview, no round-trip | player360 dashboard (read) |
| `calculate_theo_from_snapshot` (SQL) | 2025-12-13 | deterministic, RLS-enforced **minting** | `rpc_accrue_on_close`, suggestion |
| inline backfill copy | 2025-12-31 | one-time data repair | (migration only) |
| `computed_theo_cents` (materialized) | 2026-03-07 | queryable analytics | measurement views only |

**The inflection:** ADR-039 materialized theo at close **for analytics** but did not re-point the mint path to consume it (I-4). Result — a **measured-theo vs minted-theo** split with three drift sources: integer-cents truncation `(v_theo*100)::bigint` at close vs full `numeric` at accrue; `rounding_policy` applied at accrue but not at materialization; and separate transactions (Fracture B) letting inputs differ between the two evaluations. **The tell:** the measurement layer stores `computed_theo_cents` *and* `legacy_theo_cents` side by side — the team knew multiple theo lineages existed and chose to **persist both rather than unify**.

**Missing control:** a single theo owner + a conserving invariant — mint consumes the materialized value, *or* a reconciliation test (`computed_theo_cents` ⇔ theo implied by the `base_accrual` row), *or* golden theo vectors shared across TS and SQL. None exists.

### Fracture B — Non-atomic fire-and-forget settlement / L-20 (a *temporal* split)

`rpc_close_rating_slip` writes `status='closed'` + `computed_theo_cents` + an audit row — **and nothing in loyalty.** Accrual is a **separate `POST /api/v1/loyalty/accrue`**, in its own transaction, fired from the browser as fire-and-forget with a swallowed catch (`use-close-with-financial.ts:133-143`, `use-move-player.ts:288-297`, both commented "best-effort"). If the tab closes, the network drops, or accrue 500s, the slip is **closed-but-unaccrued** — and `closed+accrued`, `closed+failed`, `closed+never-attempted` are **on-disk identical**.

**The inflection:** wiring accrual as a client-side fire-and-forget HTTP call (commit `ad7a963e`, 2026-01-02) instead of a durable server-side obligation. The boundary itself is legitimate (RatingSlip owns close, Loyalty owns accrual — one cross-context transaction would violate SRM ownership), so *decoupling* was sound. The **expedient** was *how* they bridged it: transactional-outbox infrastructure **already existed** (`loyalty_outbox`, and the full Wave 2 `finance_outbox` transport) yet base accrual was bridged from the browser — and `loyalty_outbox.ledger_id → loyalty_ledger(id)` makes it a *post-accrual* channel that **cannot even drive** accrual from close.

**Missing control:** an outbox emit / durable obligation inside the close txn; a `settlement_state` column distinguishing failed from never-attempted (`accrual_kind` is *eligibility*, not settlement state); a recurring reconciliation sweep for closed-accruing slips lacking a `base_accrual` row. **The tell:** the 2025-12-31 house_edge migration ran exactly that sweep query as a *one-time* backfill (`WHERE status='closed' AND accrual_kind='loyalty' AND NOT EXISTS(ledger row)`) — proving the gap was known and only ever patched by hand.

### What the two share

Both are the same structural gap seen from two axes:
- **Fracture A is spatial** — theo computed in ≥4 places that disagree.
- **Fracture B is temporal** — theo→points settled in a different transaction/tier than the close that produced it, with no durable link.

In both, authority over a derived fact was **added at a new point-of-need without reconciling to — or subordinating to — the existing owner**, and **no conserving invariant** was placed across the sites to force agreement or surface disagreement. Each site answered a real, locally-correct pressure (instant UI / deterministic mint / queryable analytics / close-availability); the step deferred every time was identical — *reconcile the new authority back to the owner.*

> **Stated once:** the organism grew a second mouth at every point of need — a second place to compute the number, a second transaction to settle it — **without ever deciding which mouth swallows, and under no invariant that would notice the two disagreeing.** Point-of-need authority accretion during MVP, with reconciliation-to-owner as the standing deferral.

---

## 5. Root cause

**Not** any single fracture, and **not** bad design. The root cause is a **two-part structural condition**:

1. **A missing-control substrate from genesis.** The one invariant that defines the whole context — *balance = SUM(ledger)*, and by extension *one theo, one settlement* — was expressed only as prose. With no constraint/trigger/fitness-function/contract-test, the codebase had **no gate that could reject a divergent second source.** Enforcement rested entirely on developer discipline across every future RPC.

2. **Point-of-need authority accretion as the default development mode.** Under MVP pressure, each new requirement was met by adding a computation site or a settlement path *locally* — the fastest correct answer to the immediate question — with reconciliation-to-owner deferred indefinitely. Because of (1), nothing forced the reconciliation ever to happen.

The two compound multiplicatively: (2) keeps adding mouths; (1) guarantees none are ever noticed to disagree. DESIGN-GAP set the initial conditions, SHORTCUT + DUPLICATION were the growth mechanism, LATER-ADDITION + CROSS-CONTEXT-LEAK produced the load-bearing damage — but all of it was **survivable only because the missing-control substrate left no fitness function to catch any of it.**

---

## 6. Connection to the org-graph representation (and the prior efficacy finding)

The org-graph compresses all 28 fractures into `f-1` (`l_codes: L-03, L-06, L-07`) + `f-2` ("gates A–E FAIL"). This RCA sharpens a finding from the companion efficacy evaluation (`docs/00-vision/agentic-loop/agentic-harness/90-status/SKILL-GRAPH-EFFICACY-EVALUATION-v0.md`): **`f-1`'s `l_codes` mis-weight the disease.** L-03 (balance aggregate) is, per independent code verification, the *cleanest* subsystem; the actual highest-severity, load-bearing fractures this genealogy surfaces — the theo fork / silent-zero / unconsumed-materialization / non-atomic-settlement cluster (L-18, L-21, L-20, M1) — are **not** in `f-1`'s codes. If the graph is to represent the loyalty organism faithfully, `f-1` should be re-authored to cite L-18/L-20/L-21/M1 and de-emphasize L-03.

More broadly: this investigation is exactly the kind of *genealogical* finding the graph + Steward cannot produce (it gates and compresses a completed diagnosis; it does not trace origins). The genealogy is a discovery artifact; the graph is an admission-control artifact. They are complementary, not substitutes.

---

## 7. The missing control class — what would have prevented all of it

One class of control, absent throughout, would have blocked the dominant mechanisms:

1. **A single named owner per derived fact** — "one theo owner," "close-and-accrue is one obligation," "the ledger is the sole balance authority." Owner declared *and* subordinated (new sites consume the owner, never recompute).
2. **A conserving invariant with an enforcing artifact** — a generated column / trigger for `balance = SUM(ledger)`; shared golden theo vectors across TS↔SQL; a reconciliation test `computed_theo_cents ⇔ minted points`; a recurring sweep for closed-unaccrued slips. Prose is not a control.
3. **A state representation that makes a violation visible** rather than on-disk-identical to success — a `settlement_state` column, a discrepancy view promoted to an enforced gate. ADR-039 even *wrote the discrepancy query in a comment* (`20260307114918:124`) but never built it as a gate.

This is precisely the **fitness-function / policy-as-code** posture the constitutional-graph arc gestures at but explicitly defers behind the FIB §16 expansion gate. The genealogy is the empirical case *for* that posture: LoyaltyService is what a bounded context looks like after eight months with **zero fitness functions** on its core invariant.

---

## Appendix — evidence provenance

- **Baseline:** `docs/10-prd/_archive/PRD-004-loyalty-service.md`, `docs/00-vision/LoyaltyService_Points_Policy_PT-2.md`, `supabase/migrations/20251213003000_prd004_loyalty_service_schema.sql` (append-only RLS :224-236; accrual index :117-119; balance-invariant prose :174-175; drift MV :303-314), `…20251213010000_prd004_loyalty_rpcs.sql` (shared theo :165/:810; silent defaults :32-33), `SERVICE_RESPONSIBILITY_MATRIX.md:426-428,451,455`.
- **Timeline (17 migrations):** theo TS `lib/theo.ts` (git `a83365a7`, 2025-11-26); SQL theo `20251213010000`; unit fix `20251231160008`; 3 constructors `20251227170749` / `20251227180228` / `20260117170000`; rounding+v2 `20260318131945`; outbox `20251109214028`→drop `20251213003000`→restore `20260206005335`; ADR-039 cluster `20260307114435/114452/114918/115101`; valuation seed `20260320173524` (PRD-053).
- **Deep RCA:** materialization `20260307114918:114-124,375-382`; mint-still-recomputes `20260318131945:270-276`; measurement-only consumer `20260307115131:18`; swallowed catch `hooks/rating-slip-modal/use-close-with-financial.ts:133-143`, `use-move-player.ts:288-297`; accrue route `app/api/v1/loyalty/accrue/route.ts`; settlement integration commit `ad7a963e` (2026-01-02, ISSUE-47B1DFF1); known-gap one-time backfill `20251231160008:169-178`.
- **Fracture register:** `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (L-01..L-15 §2), accrual audit (L-16..L-21), consolidation review (M1..M5), `D3LT-ORGANISM-GRAPH-v0.yaml` (f-1/f-2).
