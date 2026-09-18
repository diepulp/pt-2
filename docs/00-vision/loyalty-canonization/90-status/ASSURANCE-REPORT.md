---
arc: loyalty-accrual-architecture-discovery
phase: 5
artifact: automated + coordinator assurance (FIB §8.2)
author: coordinator
date: 2026-09-18
status: assurance — not authority (FIB §8.2); no human gate on this artifact (§8.3)
---

# Assurance Report — Phase 5 terminal package

**Verdict: READY FOR PHASE 6.** The terminal artifact passes the automated checks, meets every CR-01 cap, and addresses each FIB §15.1 and §16 item. Nothing here ratifies anything. §16.4's last bullet ("received the final architectural disposition") is by definition open until the human acts.

## 1. Automated checks

| Check | Result |
|---|---|
| `check_anchors.py --strict` on `00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` | 49 checked, **0 broken, 0 abbreviated** |
| `check_anchors.py` whole arc | 907 checked, **0 broken**; 16 abbreviated (all in Phase 1 archive/recon, none in the Phase 5 files) |
| Terminal skeleton (brief §5, §0–§15) | 16/16 sections present |

## 2. CR-01 prose budget

| Artifact | Lines | Cap | |
|---|---|---|---|
| `40-deliverables/expert-advisories/SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md` | 94 | 120 | ✅ |
| `40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md` (phase-4 revision) | 158 | 200 | ✅ |
| `40-deliverables/ADVERSARIAL-ARCHITECTURE-REVIEW.md` | 94 | 120 | ✅ |
| `40-deliverables/LEAD-ARCHITECT-REVISION-NOTE.md` | 41 | 60 | ✅ |
| `00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` | 199 | 200 | ✅ |
| `40-deliverables/ADR-DISPOSITION-MATRIX.md` | 69 | 80 | ✅ |
| `40-deliverables/MIGRATION-BOUNDARY.md` | 49 | 60 | ✅ |
| `90-status/HARNESS-FINDINGS.md` | 45 | 80 | ✅ |

## 3. Coordinator spot-verification of load-bearing anchors (read in the worktree 2026-09-18)

| Claim | Anchor | Holds |
|---|---|---|
| ADR-019 D2 requires `policy_version` in the pin (HG-1 closure) | `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:57` | ✅ |
| ADR-019 Path 1 trigger = "Rating slip close"; D3 TS = preview only | `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`, `:61-65` | ✅ |
| All rating-slip theo is authority class `estimated`; governed label `rating_slip.theo` (S-03 vocabulary cure) | `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47`, `:93` | ✅ |
| Pins rewritten and ledger re-minted historically (HG-2, P0-2, P3-1 refutation) | `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:15-16` | ✅ |
| Mint writes a zero-point `base_accrual` row (why "owed" terminates) | `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:280-312` | ✅ |
| SRL §9.2 = ADR-backed semantic amendment (H-1) | `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:204-206` | ✅ |
| ADR-014: no automatic re-accrual (H-4 item 11) | `docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:244` | ✅ |
| ADR-054 D6 no hidden triggers; ADR-039 rejected a close trigger (H-3 c) | `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:120-122`; `docs/80-adrs/ADR-039-measurement-layer.md:211` | ✅ |
| Header reward button defaults balance to 0 (S-08 d) | `components/player-360/header/issue-reward-button.tsx:71` | ✅ |

## 4. FIB §15.1 / §16 walk

| Item | Where satisfied | Status |
|---|---|---|
| §15.1 responsibility · ownership · cross-context facts · consumer direction · durable semantics · controls | terminal §1, §2, §3, §7, §5, §9 | ✅ |
| §16.1 end-to-end without archaeology; producers/consumers mapped; duplicated authority; timing/persistence | terminal §0/§4; map + register (Phase 1); §8; §3/§5 | ✅ |
| §16.2 one authority per material meaning; explicit consumer sources; re-derivation removed/justified; durable vs presentation; simpler | terminal §2, §7, §8, §6, §14 | ✅ (in-flight estimate kept as a justified second evaluation site, same body) |
| §16.3 one coherent terminal; retained vs accident; migration boundary; input to a later FIB | terminal §8, §12 → `MIGRATION-BOUNDARY.md` (15 must-change / 7 must-not, `[H-n]` tagged) | ✅ |
| §16.4 target vs current distinguished; ADR conflicts explicit; no historical artifact as target; human authority only at real boundaries | terminal §8 (Class B column), §10 → matrix (47 rows, 21 need a named Phase 6 answer); ADR-068 draft not used as premise; §13 H-1…H-6 each tied to a §8.3 item | ✅ except final disposition → **Phase 6** |
| §16.5 smallness | terminal §14: every measure falls or holds; additions = settlement state (replaces sentinel) + H-3 trigger (replaces browser hook) | ✅ answered "yes, simpler" |

## 5. Stop-condition ledger at close of Phase 5

No open halt. HS-01 resolved by the user (CR-01 §4 reworded). HG-1 and HG-2 were closed by making definitions identical. S-06 and S-09 are carried into H-1 and H-3, and S-10 into H-4. S-11 is a failure of candidate B, not a halt of the arc. S-12 is fixed by vocabulary (H-1).

## 6. Residual risks for the human (assurance view; not decided)

1. **H-3 has no gate-free option.** Each trigger mechanism needs a human decision. Until one is chosen, the target's obligation owner has no mechanism.
2. **A amends ADR-019 D2 and Path 1**, and H-5(b) is still open. So A is not "keep the ADRs literal". B is, but B fails S-11.
3. **The target is only as good as H-4.** Items 1, 2, 7 and 8 change minted values; item 11 changes which history gets minted.
4. **The CR-01 coordinator paragraphs (H-6) were never reviewed by an expert advisory.** CR-01 dropped the financial-model and canon-propagation advisories. If H-6 is overturned, the target's §6 (no event, no outbox) and its liability-consumer obligation need re-examination.
