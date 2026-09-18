---
arc: loyalty-accrual-architecture-discovery
phase: 4-revision
date: 2026-09-18
status: working-evidence (FIB §8.1) — Class C, provisional until Phase 6
author_role: lead-architect (bounded brief `../10-requirements/LEAD-ARCHITECT-INVOCATION-BRIEF.md` §0)
answers: ADVERSARIAL-ARCHITECTURE-REVIEW.md · revises: RESPONSIBILITY-MODEL-AND-CANDIDATES.md (in place)
---

# Lead Architect Revision Note — Phase 4

**Result:** 15 findings accepted (3 with a residual routed to the human), 1 refuted; 2 sub-claims refuted inside accepted rows. **HG-1 closed. HG-2 closed. No HARD STOP.** Preference **A unchanged**; its basis changed (below).

| Id | Disposition | Evidence / what changed |
|---|---|---|
| P0-1 | **accepted** | B's projection is published by LA (the meaning's owner); analytics reads every closed slip (`hooks/dashboard/use-table-slip-analytics.ts:122-129`). S-11 **live for B as written**; B marked *failed as written*; PM-owned projection named as the 2-producer alternative. |
| P0-2 | **accepted**; one sub-claim refuted | Version made load-bearing (§2 elements 2–3; body changed without a version, `supabase/migrations/20251213010000_prd004_loyalty_rpcs.sql:32-33` → `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:47-51`). B gains a version-retention control. *Refuted:* "B stores the value → it becomes A". Storing theo in LA's envelope leaves LA the owner; A/B differ by owner, not by storage. |
| P1-1 | **accepted** | ADR-019 D2 lists `house_edge`/`decisions_per_hour` under `loyalty` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57`). A now **amends D2**; §5 reason 2 is marked dependent on that amendment (answers Q6). |
| P1-2 | **accepted → routed (HG-4)**; third option refuted | No gate-free trigger. Options (a) drain, (b) command (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:115`), (c) settlement DB trigger go to Phase 6. The reviewer's "realise on next LA write" is rejected: balance lags without bound (answers Q5). |
| P1-3 | **accepted** | Totality control added to element 5: deterministic preconditions become state or eligibility at settlement; LA creates its own missing balance row; owed = not yet run (answers Q4 — no failure fact needed). |
| P1-4 | **accepted → routed** | §8.3(2) item 11 (retro-accrual horizon), shared by both candidates. |
| P1-5 | **accepted → routed (residual)** | Element 1 + item 9: corrections are ledger adjustments, never edits of a settled record or pin. Which adjustment path, and whether a re-settlement fact is wanted, stays human. |
| P1-6 | **accepted** | B names PM as owner of the computability predicate; the predicate/evaluation split is stated as B's two-owner seam. |
| P2-1 | **accepted** | Reason 4 reworded: vectors are load-bearing in both; A's edge is 1 settled site vs 2 and no version retention. |
| P2-2 | **accepted** (with note) | Lock target = projection row; P6 vs D6 is a matrix entry. Note: both serialise on the same row (`docs/80-adrs/ADR-044-cross-property-recognition-entitlement.md:181`), so it is idiom, not architecture. |
| P2-3 | **accepted** | "Reporting deltas (intended)" line in both candidates. |
| P2-4 | **accepted** | Open Q3 reframed as ownership of compliance-only analytics theo. |
| P2-5 | **accepted** | PM row: stores but does not own loyalty terms, incl. `accrual_kind`. |
| P3-1 | **refuted** | "Re-read, not amend" is not supported. ADR-039 D1 §5 requires artifacts to be "reproducible from domain truth" (`docs/80-adrs/ADR-039-measurement-layer.md:61`); pre-target values are not reproducible (pins rewritten, `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`). A also treats settled theo as a PM domain fact, not a measurement-layer artifact. "Re-read or amend" kept; to the disposition matrix. |
| P3-2 | **accepted** | Q5 closed: F5 suffices for liability (CD-35). |
| P3-3 | **accepted** | MEAS-001 comparand retired in both; "5 = 8 live − 3 in-flight" basis stated. |

**What changed in the candidates.** Shared core: the pinned `policy_version` is load-bearing (one constructor, version bump on any body/default/rounding change, vectors per version). Corrections never edit settled state. Totality control. Lock target fixed. Shared temporal scope for pre-target records. **A:** amends ADR-019 D2; ADR-039 D1 §5 re-read-or-amend stays open; reporting deltas added. **B:** projection owner named (LA); S-11 live, failed as written; computability-predicate owner (PM); version-retention control; history may carry a second at-rest representation (answers Q3). §8.3(2): item 8 widened, item 9 constrained, item 11 added. The open questions shrank from 6 to 3.

**HG-1 closure.** In both candidates *settled theo* = ADR-019 D1 as specified by the record's pinned `policy_version` (already required, `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:57`), over inputs frozen at settlement. Both the version and the inputs are immutable after settlement, so B's accrual-time evaluation yields the value as of settlement, the same as A. B pays for this with version retention, which is a cost of its ownership choice, not a different meaning. Class B caveat: the field exists today with inconsistent literals (`loyalty_points_v2` vs `v2024.1`, CD-17) and has not tracked past body changes. That is why the target makes it load-bearing; it is not proof the field already works.

**HG-2 closure.** Pre-target records take one human-chosen posture for value (item 8, widened to all pre-target records) and one for obligation (item 11). Both bind A and B identically. Neither candidate re-derives history under its own rule.

**Preference.** A, unchanged in direction. The basis changed: reason 2 is downgraded (it depends on the D2 amendment); reason 4 is narrowed; reason 1 is strengthened, because B as written now fails FIB §4.4 (S-11) and its only repair has two producers. A's costs are on the record: the ADR-019 D2 and Path 1 amendments, and the ADR-039 D1 §5 question.

**Answers to review §5:** Q1: LA; S-11 live and B failed as written (candidate failure, not an arc halt). Q2: yes; B retains every versioned body. Q3: the shared posture decides; if the column is kept, B has 2 historical representations. Q4: yes, via totality. Q5: (a)/(b)/(c) go to Phase 6; none is gate-free. Q6: yes; reason 2 is now conditional.
