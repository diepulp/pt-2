# H-2 — Authority-Candidate Analysis for ADR-068 (`e3` theo seam)

**Produced by:** `split-brain-authority`, engagement step 7, 2026-09-16.
**Ordered by:** `../90-status/H-2-directive.md` (ledger step 0.4a). **Consumed by:** the Lead Architect's ADR-068 draft (`H-2-LEAD-ARCHITECT-INVOCATION-BRIEF.md`), then the human at **H-2**.
**Status:** analysis only. **This document selects nothing.** It lays out the candidates; the ratified `authoritative_site` is a human decision (ADR-065; FIB §15). A lead is stated in §5 and labelled as one. The experiment's "no adjudication by skill" rule is still proposed, not ratified (FIB-D1 amendment draft §C.1).

**Bound.** Seam `e3` / meaning `meaning-accrual-basis` / authority scope `loyalty-accrual-theo-basis` only. No implementation plan, mechanism, ordering, or migration. No consumer or call-site inventory beyond `E3-PRE-ADR-RECONNAISSANCE.md` §3. `lib/theo.ts` is cited only as the frozen envelope states it (E-01): dependency traversal from it stays a scored lane activity.

**Evidence set (frozen; nothing outside it):**
- `../00-authority/e3-sgsl-envelope-at-freeze.json` ("envelope")
- `agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml` ("Steward ruling")
- `../00-authority/E3-PRE-ADR-RECONNAISSANCE.md` ("recon")
- `../00-authority/E3-BASELINE-FREEZE.md`
- `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §4 (Fracture A/B mechanics only), §5, §7 ("RCA")
- `docs/80-adrs/ADR-039-measurement-layer.md` D3 + Approval Conditions
- ADR-019 D1/D2 as cited in recon §5
- `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md`

---

## 1. The fracture, classified

| | |
|---|---|
| **Fracture types** | **Projection Drift** (one derived value, theo, evaluated independently at close and at mint) + **Authority Ambiguity** (neither evaluation is declared the authority; the governance binding records ADR-039 D3 as `implemented` at close and `bypassed` at accrual) |
| **Origin mechanisms** | **Later-addition**: ADR-039 materialized theo at close for measurement and did not re-point the mint path (RCA §4 Fracture A, inflection I-4). On a **missing-control** substrate: no conserving invariant across the sites (RCA §5.1, §7.2) |
| **Severity** | Not re-rated here. The envelope and the Steward ruling carry the seam's governed state (`contested`, three triggers) |
| **What is and is not split** | The **formula** is already single: both sites call `public.calculate_theo_from_snapshot` (IMMUTABLE; recon §1). The **value** is split: its precision, failure posture, and time of evaluation differ (§2). This is the RCA's "the numbers are usually correct; the labels lie about their authority" shape |

## 2. Facts every candidate must answer to

Each fact comes from the evidence set and is a place the two evaluations can diverge today (recon §2.3; RCA §4 Fracture A).

| # | Fact | Anchor |
|---|---|---|
| F1 | **Precision.** Close stores integer cents, `GREATEST((theo × 100)::bigint, 0)`. Mint computes full `numeric` theo, then applies conversion rate and the snapshot's `rounding_policy` | recon §2.1 (`20260307114918:115`, landing at `:137`), §2.2 (`20260318131945:272-281`); RCA §4 |
| F2 | **Failure posture.** Close defaults theo to **0** when the snapshot is NULL or the computation throws ("malformed snapshot must not block slip close"). Mint **raises** `LOYALTY_SNAPSHOT_MISSING` | recon §2.1 (`:116-121`), §2.2 (`:260-270`); ADR-039 DA P1-2 via recon §4 |
| F3 | **Other close paths write theo too.** `rpc_move_player` materializes on source-slip close; `rpc_start_or_resume_visit` sets stale slips to `0` | recon §2.1 (`20260307114918:367-392`, `:554-562`) |
| F4 | **Time and transaction.** Close and mint run in different transactions, roles' contexts, and times; mint reads the persisted row at mint time | recon §3 structural fact; RCA §4 Fracture B |
| F5 | **Permanence.** A minted `metadata.calc.theo` is append-only evidence; base accrual is idempotent per slip | recon §4 (ledger RLS `20251213003000:224-236`; partial unique index) |
| F6 | **Legacy nulls.** `chk_closed_slip_has_theo` is `NOT VALID`: it constrains new rows only | recon §4 (`20260307114918:657-663`) |
| F7 | **ADR-039's lifecycle.** ADR-039 is `approved_conditional`; Approval Condition 3 bars "Accepted" until SRM registration. D3 materializes theo "for theo discrepancy measurement"; it does not state that accrual must consume the value | ADR-039 D3 (`:199-213`), Approval Conditions item 3; envelope `governance_state` |
| F8 | **Edge direction.** `e3`: `loyalty-service` **consumes** `rating-slip-service`; data flows RatingSlip → Loyalty | envelope `affected_edges[0]` |

## 3. Candidates

Two candidates are genuinely supported by the evidence. A third shape is recorded because the evidence invites it, but it does not settle the contested meaning on its own (§3.3). Shapes considered and not carried are in §4.

### 3.1 Candidate A — the close-time materialized value

| Aspect | Record |
|---|---|
| **Proposed authority site** | The value `rpc_close_rating_slip` materializes: `rating_slip.computed_theo_cents` (graph label `rpc_close_rating_slip`, anchor `20260307114918_adr039_close_slip_materialize_theo.sql:114-124`). Owning context: RatingSlipService (ADR-039 schema table assigns the column to it) |
| **Relation to ADR-039 D3** | **Conforms, and extends its purpose.** D3 materialized theo for measurement (F7). A keeps that and makes the same value the accrual theo basis. It supersedes nothing, but it adds a purpose D3 did not state, so the ADR must say so explicitly. It inherits D3's conditional lifecycle: conforming does not lift ADR-039 above `approved_conditional` |
| **Governing evidence** | Binding posture `implemented` at close / `bypassed` at accrual (envelope `governance_state.governing_decisions[0].implementation_posture`). RCA §4 names the inflection as "did not re-point the mint path to consume it" and lists "mint consumes the materialized value" first among missing controls. RCA §7.1: "new sites consume the owner, never recompute". F8: the graph edge already runs Loyalty → consumes → RatingSlip |
| **Invariants** | `inv-one-theo-authority`: satisfies required control 1 (single named owner, subordinated) for the accrual path by construction. Does **not** address control 2 (TS↔SQL golden vectors; the envelope's gap names `lib/theo.ts`). `inv-durable-close-to-accrual-obligation`: not satisfied by the owner choice, since close and mint still run separately (F4). It does make the "materialized theo ⇔ minted points" reconciliation a comparison against one stored value. `inv-ledger-balance-conservation`: neutral |
| **Subordination rule** | The mint path consumes the materialized value and never re-evaluates theo. No accrual path may call the theo formula itself. Every other surface renders the owner's value |
| **Architectural consequences** | (1) **F2 becomes part of the ownership decision.** A close-time `0` sentinel for missing or malformed snapshots would be minted as zero points. The close RPC's own comment already records the hazard: "Defaulting to 0 preserves write-path availability but can mask data-quality issues" (`20260307114918:123-124`). The ADR must decide whether the owner's value must distinguish "unknown" from "zero", or accept that. (2) **F3:** the stale-slip `0` written by `rpc_start_or_resume_visit` also becomes accrual truth. (3) **F1:** accrual inherits cents precision; points for an identical slip may differ from today's recompute at rounding boundaries. Already-minted rows are untouched (F5). (4) **F6:** closed slips created before the constraint can carry NULL; the rule must say what the owner's value is for them. (5) Authority rests on a column whose "set once, immutable thereafter" invariant is stated in prose in ADR-039 D3, which is the RCA §5.1 missing-control condition |
| **Unresolved risks / contradictions** | Placing accrual authority on a conditional ADR. Availability (close must not block on loyalty) vs truthfulness (a silent zero becomes permanent ledger evidence): A forces that tension into the open. Whether cents precision is an acceptable basis for points is a policy question the evidence does not settle |

### 3.2 Candidate B — the mint-time evaluation

| Aspect | Record |
|---|---|
| **Proposed authority site** | The theo evaluated inside the minting RPC (graph label `mint_points_rpc`, a semantic label per HF-001; anchor `20260318131945_snapshot_rounding_policy.sql:270-276`, the body of `public.rpc_accrue_on_close`), recorded as `loyalty_ledger.metadata.calc.theo`. Owning context: LoyaltyService |
| **Relation to ADR-039 D3** | **Partial supersession, of D3's binding to accrual rather than of D3 itself.** Materialization can remain for measurement, but the governance binding's reading that accrual `bypassed` D3 would have to be declared not to apply. The materialized column is then re-scoped as a non-authoritative measurement value. If the ADR instead ends materialization, that is a full supersession of D3 and collides with `chk_closed_slip_has_theo` (F6) |
| **Governing evidence** | ADR-019 D1/D2: deterministic accrual from `policy_snapshot.loyalty` (recon §5). RCA §4 describes the mint site as "deterministic, RLS-enforced minting". Fail-loud posture (F2). Full `numeric` precision plus the snapshot's `rounding_policy` (F1). The minted record is permanent evidence (F5) |
| **Invariants** | `inv-one-theo-authority`: control 1 is satisfied **only if** the materialized value is removed or re-labelled into a separate authority scope. Close runs before mint (F4), so it cannot consume the mint's value, and a close-time evaluation remains either way. Control 2 not addressed. `inv-durable-close-to-accrual-obligation`: not satisfied by the owner choice; the reconciliation becomes "measured value checked against minted value". `inv-ledger-balance-conservation`: neutral; the ledger already holds the value |
| **Subordination rule** | No surface may present the close-time value as the accrual basis. The materialized value must be declared a measurement value in its own scope and reconciled against the minted value within a declared tolerance. ADR-065 permits this only if the scopes are genuinely partitioned: at most one active ratified site per `(meaning, authority_scope)` |
| **Architectural consequences** | (1) F2 is **not** part of the ownership decision: the owner already fails loud, and the close-time zero stays a measurement concern. (2) Two evaluations persist by design, so the split is managed by scoping and reconciliation, not removed. (3) The accrual authority stays in LoyaltyService, against the graph's consumption direction (F8): Loyalty computes a fact from RatingSlip's raw fields rather than consuming a RatingSlip-published value. (4) Inputs may differ between close and mint (F4); the minted value reflects the persisted row at mint time |
| **Unresolved risks / contradictions** | RCA §4's "tell" is that the team "chose to persist both rather than unify". Unless B's scope partition is real and enforced, it risks re-ratifying that choice. It also leaves the binding's `bypassed` posture to be re-read rather than cured. SRL Rule 4 (no consumer re-derivation) makes B require an explicit derivation grant for Loyalty |

### 3.3 Shape C — the shared formula as the authoritative site (recorded; does not settle the contested meaning on its own)

| Aspect | Record |
|---|---|
| **Proposed authority site** | `public.calculate_theo_from_snapshot` (IMMUTABLE; `20251227170840_harden_accrual_json_casting.sql:23-67`); every site becomes an evaluation of the owner |
| **Relation to ADR-039 D3** | Conforms (D3 itself evaluates this function) |
| **Governing evidence** | Both sites already call it (recon §1). It is the literal form of the "single-formula-owner" cure (TIA canon) |
| **Why it is not carried as a candidate** | The formula is **already** single-owned, and every divergence the RCA and recon document (F1 precision, F2 failure posture, F3 other close paths, F4 time of evaluation) sits **outside** the formula. Ratifying C discharges `contested_or_unratified_authority` in letter and leaves `ownership_or_semantics_unestablished` untouched: two value evaluations would still disagree, with nothing declaring which one is the accrual basis |
| **Use to the human** | C is a valid **companion** to A or B (the formula stays single, and no site may compute theo other than through it), not an alternative to them. It is also the natural home of control 2 (TS↔SQL golden vectors), whatever owner is chosen |

## 4. Shapes considered and not carried

| Shape | Why not carried |
|---|---|
| **A new theo record owned by neither site, consumed by both** (e.g. a settlement-scoped value fixed once and read by both the column and the ledger) | On `e3`'s evidence it reduces to A (the value is fixed at close, before mint exists; F4) plus the Fracture B durable-obligation control (RCA §7.1 "close-and-accrue is one obligation", §7.3 `settlement_state`). The difference is mechanism, not authority. Mechanism belongs to the lanes, and the Steward's containment forbids connecting a consumer to `loyalty_outbox` until its envelope is canonical |
| **Partitioned scopes with no reconciliation** (estimate at close, settlement at mint, both ratified) | ADR-065 allows partitioned scopes, but the only contested scope on record is `loyalty-accrual-theo-basis` (envelope `authority_site_facts.authority_scope`). Two ratified sites for that one scope violate the invariant, and a partition without a conserving control is the RCA §5 condition again. As a variant of B *with* reconciliation it is already covered in §3.2 |
| **`lib/theo.ts` as a competing authority site** | The envelope names it only as the subject of a control gap (no golden vectors against the SQL function). The evidence set does not record it as an observed competing site; the graph lists two. Its disposition is sealed (E-01) |

## 5. Lead for the human and the Lead Architect (labelled; not a disposition)

**Lead: Candidate A** is better supported by the governance record as it stands. The binding already marks close `implemented` and accrual `bypassed` against D3. The RCA names the unconsumed materialization as the inflection and lists "mint consumes the materialized value" first among the missing controls. The graph's `e3` edge already points Loyalty at RatingSlip as the consumer (F8). A is also the only candidate that removes the second value evaluation from the accrual path instead of scoping it.

**What would move the lead to B:** a ruling that a silent close-time zero (F2, F3) is unacceptable as minted truth and should not be fixed at the owner, or that cents precision (F1) is not an acceptable basis for points. Either makes the mint's fail-loud, full-precision evaluation the better owner, at the cost of keeping two evaluations under a scope partition and a reconciliation control.

**Questions the ADR must answer under either candidate:**
1. Conform to or supersede D3: A conforms and extends; B partially supersedes the binding.
2. The failure posture (recon §6 item 2): **part of the ownership decision under A**; an implementation detail under B.
3. The subordination rule, stated generically (recon §6 item 3); surfaces beyond the two graph sites are sealed.
4. Whether C is adopted as a companion rule (single formula, and the home of the TS↔SQL golden-vector control).

## 6. Non-goals of this analysis

No selected site; no `authoritative_site` value; no implementation plan, ordering, mechanism, migration, or consumer inventory; no widening past `e3`; no graph or Lane 2 act. The sibling hazards (e7, e10, e13, e17, e18) are not prerequisites (Steward ruling containment).
