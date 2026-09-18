---
arc: loyalty-accrual-architecture-discovery
phase: 5
artifact: harness findings (FIB §15.2)
author: coordinator
date: 2026-09-18
status: working-evidence (FIB §8.1) — observations, not governance; cap 80 lines (CR-01)
---

# Harness Findings — what SGSL / Steward / graph / tooling did for this arc

**Summary.** The harness was decisive for *governed intent* (Class A) and nearly silent on *implementation reality* (Class B): every load-bearing architectural fact came from grep and anchored reading, not the graph. Its most valuable act was negative — proving no ratified decision names the theo owner. Its largest cost was ceremony: the arc's own prose volume triggered CR-01. Inherited e3 findings HF-001…HF-005 and GF-001 (`docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/90-status/HARNESS-FIELD-FINDINGS.md`) are carried forward and re-confirmed where noted.

## Findings by FIB §15.2 category

| Id | Category | Finding | Evidence |
|---|---|---|---|
| LH-01 | materially improved understanding | The SGSL envelope made the governance gap provable in one pass: live envelope == e3 freeze envelope (23/23); one governing decision bound (ADR-039 D3, `approved_conditional`), `authoritative_site: null`, `contested`. Without it, "no ratified owner of theo" (C-1) would have been an archaeology claim, not a checked fact. | `30-references/GOVERNED-INTENT-RECORD.md`; `30-references/ADR-DECISION-INVENTORY.md` C-1 |
| LH-02 | materially improved understanding | GitNexus (index `6b8d9372`, verified identical to the worktree for the accrual surface) made the TS call graph authoritative Class B evidence: e.g. `lib/theo.ts` has exactly one importer; `useAccrueOnClose` has zero consumers. User ruling elevated its standing mid-arc. | ledger change log 2026-09-17; `30-references/recon/DOWNSTREAM-CONSUMERS.md` |
| LH-03 | lacked implementation coverage | 6 of 12 accrual surfaces have no graph representation; SQL functions are not symbols and `.rpc()` calls are not edges, so every TS↔RPC boundary and the entire SQL accrual core (4 theo bodies, 4 close paths, 7 balance writers) was grep-only. `impact(upstream)` returned 0/partial for every producer; `context()` stayed `lower-bound` throughout. | `30-references/GOVERNED-INTENT-RECORD.md`; `30-references/recon/ACCRUAL-CORE.md` provenance note |
| LH-04 | preserved stale semantics | Graph node `meaning-accrual-basis` labels the balance while its `authority_scope` names theo (S-01); graph vs SRM disagree on `computed_theo_cents` producer count (1 vs 3). The graph carried a conflation the code does not have. Re-confirms HF-001/HF-004 (label vs referent; graph lags decisions). | ledger S-01; `30-references/GOVERNED-INTENT-RECORD.md` |
| LH-05 | preserved stale semantics | Authority skills and memory carried stale or phantom claims into the evidence corpus: the "accrual authority audit" (L-16…L-21) cited by memory, the e3 freeze record and the Phase 1 brief does not exist in any worktree or git history; June diagnosis "liability LIVE S4" stale on liveness (`rpc_snapshot_loyalty_liability` has no caller); RCA "four theo sites" stale (five + consumer recompute). | ledger change log 2026-09-17; handoff §4 "Corrections" |
| LH-06 | over-constrained reasoning | CR-01 §4 as first written used an *ownership* pair (measurement publishes vs Loyalty derives) as its example of a *meaning* difference. The Lead Architect applied the narrower operational test but correctly flagged the literal conflict; the coordinator could not narrow a user-imposed stop and halted (HS-01). User reworded §4: ownership ≠ meaning. Lesson: stop conditions must name the test, not an example that embeds an answer. | ledger HS-01; CR-01 §4 (superseded wording retained) |
| LH-07 | over-constrained reasoning (averted) | The reworded §4 then caught a real temporal-meaning divergence the old example would have missed: B evaluating at read time vs A at settlement (HG-1), and pin-rewritten history (HG-2). Both closed by making definitions identical, not by preference. The *right* stop condition was productive, not ceremonial. | ledger HG-1, HG-2; `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:15-16` |
| LH-08 | required manual architectural synthesis | No harness artifact produced a responsibility model, candidate, or smallness count; the Steward rules on admission/governance and SGSL briefs facts, but neither synthesizes. All Phase 2–5 content came from bounded Lead Architect invocations over the Phase 1 archive. Consistent with HF-005 (architect intake not harness-aware) — the brief, not the skill, supplied the harness context. | `10-requirements/LEAD-ARCHITECT-INVOCATION-BRIEF.md` §0–§2 |
| LH-09 | required manual architectural synthesis | The harness detected the Phase 6 decision (S-06: owner decision = SRL §9.2 amendment; SRL has zero loyalty terms) but, as HF-003 predicted, neither routes nor records it — routing lives in this ledger by hand. | ledger S-06; HF-003 |
| LH-10 | created unnecessary ceremony | Phase 1 produced 1,764 lines of recon + a 442-line map + 216-line register before any responsibility was named; the planned three parallel advisories + separate deriver would have added ~1,500 more. CR-01 cut Phase 2 to one 94-line advisory and merged 2B+3. Whether anything was lost is an unverified counterfactual: Phase 4 did not attribute any finding to a missing advisory, but its P1-1 (ADR-019 D2 files game parameters under loyalty) and P1-2 (ADR-049 cross-context command) sit in ground the canon-propagation advisory was scoped to cover. Re-confirms HF-002 (gate density / assurance ceremony). | ledger CR-01 §Finding; phase table |
| LH-11 | created unnecessary ceremony (operational) | A session rate limit killed the Phase 1 consolidator (after it wrote both files); the user paused the parallel advisory dispatch. Multi-agent fan-out cost more in coordination than it bought in accuracy for a convergent evidence base. | ledger change log 2026-09-17, 2026-09-18 |
| LH-12 | lacked implementation coverage (post-arc, user-surfaced 2026-09-18) | **The database already holds the SQL call graph the arc rebuilt by grep.** `plpgsql_check` (installed on the local DB inside a rolled-back transaction) shows `rpc_accrue_on_close` and `rpc_close_rating_slip` both depend on `calculate_theo_from_snapshot`. A coordinator read-only `pg_proc` query confirmed callers: accrue, close, move, `evaluate_session_reward_suggestion`. Final bodies from the catalog beat replaying 416 `CREATE OR REPLACE` definitions over 161 names. **Limits:** (1) dependency, not read/write direction; (2) blind to dynamic `EXECUTE`; (3) **blind to copy-paste duplication**: `rpc_get_rating_slip_modal_data` carries the formula terms inline and never calls the function (T7, CD-02), so it appears only by body-text search, not as an edge; (4) the local DB state must be checked against worktree HEAD; (5) file:line anchors still come from migrations. | user report 2026-09-18; coordinator `pg_proc` query on local `supabase_db_pt-2` |

## Carried-forward e3 findings — status after this arc

| Id | Status |
|---|---|
| HF-001 label vs referent | **Re-confirmed** (LH-04) |
| HF-002 gate density / ceremony | **Re-confirmed** (LH-10); CR-01 prose budget is a working counter-measure |
| HF-003 decision detected, not routed | **Re-confirmed** (LH-09) |
| HF-004 graph/ADR temporal mismatch | **Re-confirmed** (LH-04); graph still `contested` for theo — correct, since no decision exists yet |
| HF-005 architect intake not harness-aware | **Re-confirmed** (LH-08); worked around by bounded brief, skill unedited |
| GF-001 validator back-annotation trap | Not exercised (no ADR supersession performed; §17) |

## Successor observations (not actions — any change is outside this arc, FIB §17)

1. If the Phase 6 owner decision is ratified, the graph node for the accrual basis needs relabelling (S-01) and the SGSL envelope needs the new SRL loyalty terms — a successor act.
2. SQL functions as graph symbols and `.rpc()` as edges would have converted LH-03's grep-only core into Class B graph evidence; this is the single largest coverage gap observed. LH-12 shows the cheapest source: the catalog (`pg_proc` final bodies + `plpgsql_check` dependencies), with migration files kept only for anchors. A complete SQL-layer probe needs **both** dependency edges (who calls the owner) **and** a formula-signature body search (who re-implements it). The second is the split-brain signal and the one the edge graph misses.
3. Stop conditions authored by humans should be stated as a test (LH-06); the reworded CR-01 §4 is a reusable template.
