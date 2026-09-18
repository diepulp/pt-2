---
arc: loyalty-accrual-architecture-discovery
phase: 4
reviewer: devils-advocate (single pass)
date: 2026-09-18
status: assurance (FIB §8.2) — not authority
object: 40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md (171 lines, cited as `RMC §n` / `RMC:line`)
---

# Adversarial Architecture Review — Candidates A and B

## 0. Executive verdict — Ship with gates (assurance, not a decision)

**A holds up better.** It has one owner for settled theo **and** one owner for its computability. Its value is fixed at settlement, so it does not move when the formula body or a pin is later corrected. B is stuck on two options, and both fail. If Loyalty publishes the analytics projection, Loyalty evaluates theo for compliance-only records. That makes S-11 **live as B is written**, not conditional (P0-1). If play measurement publishes it, B has two producers of settled theo. B also evaluates at read time, and that exposes a gap in the shared definition: nothing binds the *formula version* (P0-2). **CR-01 §4 does not fire on the text as written for records settled under the target.** The two latent triggers (HG-1, HG-2) must be closed by wording before Phase 5. Both candidates pass the smallness test. The shared core has three real gaps that neither candidate closes. The obligation mechanism has no option free of a gate (P1-2). "Owed" collapses failed and never-attempted (P1-3). The "owed" query retro-mints history by default (P1-4).

## 1. Twelve dimensions × candidate (IDs → §2)

| Dimension | A | B |
|---|---|---|
| hidden duplicated authority | computability owned by PM alone — survives | **P0-1** (projection owner), **P1-6** (computability split PM/LA) |
| unnecessary representations | 1 value; envelope references it — survives | envelope theo + read-time projection = 2 values per eligible record (P0-2) |
| cross-context re-derivation | none for settled theo; estimate is a D3-sanctioned projection | analytics re-derives from the record (the RMC:111 author concedes FIB §4.9 suspicion) |
| missing consumers | MEAS-001 widget/report loses its (empty) comparand — P3-3 | same, plus historical analytics revalued (P2-3) |
| transaction inconsistency | none once frozen; the obligation gap is shared (P1-2) | evaluation at accrual time — sensitive to edits between settlement and drain (P1-5) |
| failure invisibility | **P1-3** (shared) | **P1-3** (shared); plus LA evaluation failure on a `settled` record (P1-6) |
| replay / idempotency | record key OK; retro-owed history P1-4; correction path P1-5 | same |
| reporting regressions | P2-3 (abandoned rows, moved slips) | P2-3 + recompute over history (HG-2) |
| policy leakage | eligibility written by PM at open — P2-5 | same |
| accidental historical retention | none found; the column is kept for the analytics need (map §2 row 73), not for history | none found |
| unjustified new machinery | settlement state is justified (CD-08); obligation mechanism unresolved — P1-2 | + formula-version retention machinery if HG-1 is patched (P0-2) |
| responsibility ↔ obligation | **P1-1** ADR-019 D2 contradicted | ADR-019 literal; §4.4 violated via S-11 (P0-1) |

## 2. Findings

| Id | Sev | Cand | Finding | Anchor / evidence | Minimal fix (wording) |
|---|---|---|---|---|---|
| P0-1 | P0 | B | The analytics projection covers compliance-only records (RMC:101). Theo is materialised regardless of `accrual_kind` (map §2 row 73), and pit analytics reads every closed slip (`hooks/dashboard/use-table-slip-analytics.ts:122-129`). Under B, "published by LA's formula" (RMC:100) means **Loyalty measures non-loyalty play**, so FIB §4.4 "MUST NOT silently include player-activity measurement" is violated by construction. Moving the projection to PM instead gives 2 producers of one meaning. | RMC:100-101, :109; FIB §4.4, §18 bullet 3 | State the projection owner. If LA, mark S-11 **live**. If PM, list 2 producers and re-run §11 Q1. |
| P0-2 | P0 | B (exposes a shared gap) | "Same frozen inputs" freezes the inputs, not the function. The body has already changed semantics: defaults went from 0/60 (`supabase/migrations/20251213010000_prd004_loyalty_rpcs.sql:32-33`) to 1.5/70 (`supabase/migrations/20251227170840_harden_accrual_json_casting.sql:47-51`). "Frozen" pins have been rewritten and minted rows deleted and re-minted (`supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`, `:92`). B's read-time projection then diverges from its own envelope. A's stored value does not move. | as cited; CD-01 "one-sided formula edit" | Add formula/policy version to the frozen inputs (ADR-019 D2 already pins `policy_version`, `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:57`). B must then keep every versioned body alive, or store the value, which makes it A. |
| P1-1 | P1 | A | ADR-019 D2 places `house_edge` and `decisions_per_hour` **inside `policy_snapshot.loyalty`** and bars Loyalty from reading `game_settings` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57`). A has PM evaluate from a loyalty-namespaced pin, and RMC:38 splits the pin. Yet RMC:90 says "D1, D2 and D3 are retained". §5 reason 2 is a Class C judgment that contradicts Class A. | RMC:38, :90, :117 | A's ADR implications: "ADR-019 D2 amended (pin namespace split)". Record reason 2 as dependent on that amendment. |
| P1-2 | P1 | both | The obligation mechanism has no option free of a gate. (a) A drain needs a scheduler. None exists for loyalty; the only relay is scoped to `finance_outbox` (CD-38). (b) A same-transaction settle+accrue is ADR-049's own "**new command-level cross-context write**" (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:115`), which trips S-09 / §8.3(4). The claim "Q9: no new outcome table or event" (RMC:73) is true, but it hides the new trigger machinery. | RMC:73, :158, :166; CD-41 | Element 5 should say: "mechanism unresolved — new scheduling machinery (Q9) or a cross-context command (§8.3(4)); Phase 6." Name a third option for the Lead Architect to test: accrual realised on LA's next write for that player. Unverified, reasoning only. |
| P1-3 | P1 | both | "Settled ∧ eligible ∧ no row = owed" (RMC:59) merges never-attempted, transient failure and **permanent** failure into one state. Permanent failures today include the `LOYALTY_SNAPSHOT_MISSING` RAISE and L1 RAISE when `player_loyalty` is missing (CD-19). A permanently failing record retries forever with no reason on disk, so `recovery_owner` stays null in effect (CD-37). | RMC:59, :73; CD-37 | Add a control: "accrual is **total** over settled ∧ eligible. Every deterministic precondition is resolved into settlement state or eligibility at settlement. Owed = not yet run." If that cannot hold, a failure record is domain-necessary and must be justified under Q9. |
| P1-4 | P1 | both | Once "owed" is derived, every historical closed eligible slip with no row becomes owed. That includes all `ActiveSlipsPanel` closes (map §1 step 7; CD-41). The default is **mass retro-minting**, which is business policy the FIB forbids inventing (§18). §8.3(2) item 8 covers only rows that already minted. | RMC:148, :59 | Add §8.3(2) item 11: "retro-accrual horizon: does the obligation apply to records settled before the target?" |
| P1-5 | P1 | both (worse in B) | Item 9 (correction model) can undo PASS. If the human allows measurement-input correction, as the 20251231160008 precedent did, immutability is gone. In B, accrual at drain time then sees corrected inputs. | RMC:14, :149; CD-31 | Item 9: "corrections are ledger adjustments or an explicit re-settlement fact, never an edit of the settled record." |
| P1-6 | P1 | B | B needs PM to set `not_computable` **without evaluating theo**, so PM must know D1's input requirements. LA can still fail on a record PM marked `settled`. "Settled theo exists iff `settled`" (RMC:50) then has two owners. In A, one party both evaluates and sets the state. | RMC:50, :101 | B's controls must name who owns the computability predicate. |
| P2-1 | P2 | A | §5 reason 4 ("B's binding control is load-bearing, A's is not") is overstated. ADR-019 D3 sanctions a TS preview (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:61-63`), so while it stands the estimate runs in a second language in A too (open Q4). | RMC:119, :169 | "Golden vectors are load-bearing in both while the D3 TS preview stands. A's advantage is 1 settled site vs 2." |
| P2-2 | P2 | both | "One conserving discipline" has to settle a Class A vs Class A conflict. ADR-019 P6 requires `FOR UPDATE` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:121-123`). ADR-044 D6 uses a guarded UPDATE with no lock (`docs/80-adrs/ADR-044-cross-property-recognition-entitlement.md:162`, `:181`). Open Q2: locking a "ledger head" needs a head row, which is the projection. So the lock target is the projection row. | RMC:74, :167; CD-19 | Element 6: "lock target = projection row. One discipline chosen between ADR-019 P6 and ADR-044 D6 (matrix entry)." |
| P2-3 | P2 | both | Reporting regressions are not declared. Abandoned rows move from `0` to not-settled, which changes counts and averages in analytics that filter only `status='closed'`. Unifying the move-path duration changes theo for moved slips (CD-26). B also revalues historical rows (HG-2). | CD-08, CD-26 | Add a "reporting deltas (intended)" line to each candidate. |
| P2-4 | P2 | B | Open Q3 is framed wrongly. Performance is not the risk: analytics reads rows through PostgREST, and T1 is per-row arithmetic (reasoning only). The risk is ownership (P0-1). | RMC:168 | Q3 asks "who owns the projection", not "is it fast". |
| P2-5 | P2 | both | Eligibility (`accrual_kind`) is written by PM at open (map §1 step 1), but it is a Loyalty term (RMC:21). | RMC:21, :38 | List eligibility among the pinned loyalty terms that PM stores but does not own. |
| P3-1 | P3 | A | ADR-039 already makes `computed_theo_cents` a RatingSlip-owned materialisation, "set once at close, immutable" (`docs/80-adrs/ADR-039-measurement-layer.md:92`). D1 §5 "reproducible from domain truth" (`:61`) holds for a frozen record. So A needs a **re-reading**, not an amendment. | RMC:90, :121 | "re-read" rather than "re-read or amend". |
| P3-2 | P3 | both | Liability (open Q5): F5 is enough. No F4 need was found, and the snapshot RPC has no caller (CD-35). CD-34 stays a consumer defect outside §4.4. | CD-34, CD-35 | Close Q5 as "no". |
| P3-3 | P3 | both | Removing `legacy_theo_cents` removes the shift-report rating-coverage section's (empty) comparand (CD-52). Name it as a retired consumer. Also, the "5 settled sites" basis is not stated against the register's 8 live sites (register §10). | RMC:87-88, :105 | One clause each. |

## 3. Smallness test (FIB §16.5; current = register §10)

| Measure | Current | A | B |
|---|---|---|---|
| Theo authority/evaluation sites | 8 live, 4 bodies | 2 (settle + estimate), 1 body | 3 (accrual + analytics projection + estimate), 1 body |
| Settled-theo owners | 0 named (C-1) | 1 (PM) | 1 (LA), or 2 if the projection is PM's (P0-1) |
| Theo at-rest representations | 3 | 1 | 1 (envelope, eligible only) + derived view |
| Balance representations | 4 (+1 in flight) | 2 (ledger + projection) | 2 |
| Reconciliation paths | 3 (1 live-empty, 2 dead) | 0 | 0 declared; envelope ≡ projection enforced by tests only (implicit 1) |
| Governance machinery | 8 prose + 12 enforced controls; 7 writers / 3 disciplines | ~6 controls + settlement state + obligation trigger (P1-2) | A's controls + load-bearing formula binding + version retention (P0-2) |
| **Smaller than current?** | — | **Yes** | **Yes, less so.** No smallness P0. |

## Hard-gate / stop-condition findings

| Id | Condition | Fires now? | Evidence | Disposition proposed to the coordinator |
|---|---|---|---|---|
| HG-1 | CR-01 §4: different **temporal meaning** of settled theo (B's read-time "D1 under the current body/pin" vs A's "D1 at settlement") | **Latent, not fired.** The text claims one body and immutable inputs, but it does not bind the formula version. | P0-2 anchors | The Lead Architect adds the version to the frozen inputs (patch 1). If the revision declines, **halt**: it is a temporal-meaning divergence, not an ownership one. |
| HG-2 | CR-01 §4: different **inputs** for pre-target history. B re-derives over records that were never immutable (CD-10, CD-31) and whose pins were rewritten. A keeps the stored value. By RMC:14's own condition "the stop fires". | **Fires for historical scope unless both candidates adopt one shared historical posture** | RMC:14; `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60` | Patch 1 plus extending §8.3(2) item 8 to "all pre-target settled rows, one posture for both candidates" dissolves it into the existing Phase 6 policy item. Otherwise halt. |
| HG-3 | §18 "Loyalty beyond accrual": S-11 | **Live for B as written.** This is a candidate failure, not an arc halt ("a failed candidate is not a reason to stop", FIB §18). | P0-1 | Update the S-11 ledger row from Conditional to Live-in-B. Phase 6 must see it. |
| HG-4 | §8.3(4) / S-09: obligation mechanism | Not at Phase 4. Both options reach a gate. | P1-2 | Carry to Phase 6 as a named §8.3(4)/(5) item. |

## 4. Patch delta (minimal wording; RMC not edited by this review)

1. RMC:14 PASS line: add "…same frozen inputs **and the formula/policy version pinned at settlement (ADR-019 D2 `policy_version`)**; applies to records settled under the target; pre-target history takes one posture shared by both candidates (§8.3(2) item 8)."
2. RMC:100: name the projection owner. RMC:160: change S-11 from "Conditional" to "**Live in B as written** (compliance-only analytics)".
3. RMC:90: replace "ADR-019 D1, D2 and D3 are retained" with "D1, D3 retained; **D2 amended** (pin namespace split)". Change "re-read or amended" to "re-read" (P3-1).
4. RMC:73 element 5: replace the Q9 clause with the P1-2 wording, and add the totality control from P1-3.
5. §8.3(2): extend item 8 as in patch 1; constrain item 9 as in P1-5; add item 11 (retro-accrual horizon).
6. RMC:74 element 6: "lock target = projection row; one discipline chosen between ADR-019 P6 and ADR-044 D6".
7. RMC:119 reason 4: use the P2-1 wording. RMC:168 Q3: use the P2-4 wording.
8. Each candidate: add a "reporting deltas (intended)" line (P2-3) and the retired MEAS-001 comparand consumer (P3-3).
9. B controls: name the owner of the computability predicate (P1-6).

## 5. Questions for the Lead Architect (answer once, in the revision note)

1. Under B, who publishes the analytics projection? If the answer is LA, do you accept S-11 as live and B as failed?
2. Is the formula/policy version part of the frozen inputs? If it is, how does B evaluate a record settled under a retired body?
3. For pre-target history, does B re-derive or keep the stored column? If it keeps the column, restate B's representation count.
4. Can every deterministic accrual precondition be settled at settlement, so that accrual is total? If not, what is the failure fact, and how does it pass Q9?
5. Which obligation trigger do you carry to Phase 6? Is there any option that is neither new scheduling machinery nor a cross-context command?
6. Does A's pin split amend ADR-019 D2, and does §5 reason 2 survive once that amendment is on the record?
