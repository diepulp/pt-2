# Session Handoff — Loyalty Accrual Architecture Discovery Arc

**Written:** 2026-09-18, coordinator session on `feat/org-graph` (worktree `trees/feat/org-graph`, HEAD `ecc31747`, everything below UNCOMMITTED).
**For:** the next coordinator session. Read this, then `LEDGER.md`, then `../README.md`. Do not re-derive anything listed under §4.
**Authority:** `../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md` (PROVISIONAL; executing under the user's 2026-09-17 directive; ratification folded into the Phase 6 gate).

> **UPDATE 2026-09-18 (end of session 2) — SUPERSEDES §1–§2 BELOW.** Phases 2A→5 were executed this session per CR-01. **The arc is stopped at the Phase 6 human gate.** Read, in order: `LEDGER.md` resume brief → `ASSURANCE-REPORT.md` → `../00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` §0 and §13 (H-1…H-6). Events: HS-01 (CR-01 §4 wording ambiguity) raised and resolved by the user — §4 now reads "ownership ≠ meaning"; HG-1/HG-2 (temporal meaning; pre-target history) closed in the Phase 4 revision. **Next act: the human's Phase 6 ruling — nothing else.** No EXEC, code, graph mutation or Lane 2 grant follows from this arc without a successor directive (FIB §17).

---

## 1. Where the arc stands

| Phase | State | Evidence |
|---|---|---|
| 0 Close `e3` | **DONE** 2026-09-17 | `E3-CLOSURE-RECORD.md`; e3 ledger/README annotated; ADR-068 status note |
| 1 System evidence map | **DONE** 2026-09-17 | 5 recon records + `CURRENT-STATE-ARCHITECTURE-MAP.md` (442 lines) + `COMPLEXITY-DUPLICATION-REGISTER.md` (CD-01…CD-55) under `../30-references/`; anchor check 497/0 broken |
| 2 Responsibility model | **NOT STARTED** — Step A dispatched 2026-09-18 and **stopped by the user seconds later**, no output | prompts preserved verbatim in `../10-requirements/PHASE-2A-ADVISORY-PROMPTS.md` |
| 3 Candidates | pending | brief ready: `../10-requirements/LEAD-ARCHITECT-INVOCATION-BRIEF.md` |
| 4 Adversarial review | pending | brief ready: `../10-requirements/PHASE-4-ADVERSARIAL-REVIEW-BRIEF.md` |
| 5 Terminal artifact | pending | skeleton in the Lead Architect brief §5; assurance script `assurance/check_anchors.py` (`--strict`) |
| 6 Human gate | pending | the only planned human gate |

## 1a. CR-01 — the plan changed after §1 was written (user accepted 2026-09-18)

Read `LEDGER.md` § "Coordinator rulings" → CR-01 in full. In short: Phase 2A is now **one** advisory (split-brain adjudication of S-01…S-10, ≤ 120 lines); Phases 2B+3 are **one** Lead Architect pass (`RESPONSIBILITY-MODEL-AND-CANDIDATES.md`, ≤ 200 lines, exactly two candidates); prose budget is explicit and enforced; **hard stop** if the two candidates depend on different definitions of `theo` (or any material meaning) — surface to the human, never resolve as design preference. Financial-model and canon-propagation questions are answered by coordinator paragraph inside CR-01 and are overturnable at Phase 6. The provisional assessment that motivated CR-01 (four root causes; blast radius smaller than the June diagnosis; further recon = diminishing returns) is in the conversation record and summarized in CR-01 §Finding.

## 2. The immediate next act (SUPERSEDED by CR-01 — use this version)

1. Dispatch the single advisory: `split-brain-authority`, items 2–3 of A1 in `../10-requirements/PHASE-2A-ADVISORY-PROMPTS.md` only (one-meaning-or-two per material meaning + adjudication of S-01…S-10), output `../40-deliverables/expert-advisories/SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md`, ≤ 120 lines. No dispatch-mode question remains — one agent.
2. Adjudicate S-01…S-10 in the ledger. HALT only on a confirmed genuine §18 condition.
3. Dispatch the merged Lead Architect pass under `LEAD-ARCHITECT-INVOCATION-BRIEF.md` §0 (CR-01 amendment). **Check its output for the `## HARD STOP — semantic ambiguity` section first**; if present, halt the arc, log it in the ledger watch table, and present the two definitions to the user.
4. Phase 4 one devils-advocate pass (≤ 120 lines) → Lead Architect revision note (≤ 60).
5. Phase 5 terminal artifact (≤ 200 lines, `--strict` anchor check) + disposition matrix + migration boundary + harness findings → stop and present for Phase 6.

## 2-old. The immediate next act (as written before CR-01; kept for provenance)

1. **Ask the user how to run the three Phase 2 advisories** — parallel (original plan), sequential (spreads load; the Phase 1 consolidator was killed by a session rate limit on 2026-09-17 after writing both files), or collapsed into one. The user paused them to have their purpose explained; the explanation was given (§3 below); no mode was chosen.
2. Dispatch per `PHASE-2A-ADVISORY-PROMPTS.md` (`general-purpose` subagents, each loads one skill, writes one file under `../40-deliverables/expert-advisories/`).
3. When A1 (split-brain) lands, **adjudicate sightings S-01…S-10** in the ledger watch table. HALT only if A1 confirms a genuine FIB §18 condition; S-03 is the strongest candidate. S-09/S-10 are conditional and become Phase 6 human questions, not decisions.
4. Run `python3 90-status/assurance/check_anchors.py` after every agent write.
5. Step B deriver → `../40-deliverables/RESPONSIBILITY-MODEL.md` (brief §Step B).
6. Phase 3 → 4 → 5 per the briefs; then stop and present the terminal artifact for Phase 6.

## 3. Why Phase 2 is split into advisories + derivation (told to the user 2026-09-18)

FIB §7.4: experts advise on specific concerns; the Lead Architect synthesizes. Three advisories precede one deriver so the responsibility model rests on expert classification of the 55 register fractures rather than on the deriver's own reading:
- **split-brain-authority** — fracture type/severity per CD row; one-meaning-or-two per material meaning; candidate *responsibilities* (never sites) with evidence; adjudication of S-01…S-10; decay-pattern mapping to cure class.
- **financial-model-authority** — is the accrued fact a financial fact under ADR-052; obligations from ADR-053/054/056 + Wave 2 outbox; ledger + propagation advice; explicit list of options that would cross a financial boundary (§8.3(4) gate); confirm/overturn the provisional "not relevant" on ADR-052…057.
- **system-canon-propagation-authority** — exemplar applicability (TIA semantic root, outbox, financial value surface); minimal SRL term set (as advice, not a draft); register/map deltas; strategy §3/§6 vs evidence; anti-pattern list for Phase 3.

## 4. Facts established — do not re-derive

**Class A (governed intent).** Live SGSL envelope == e3 freeze envelope (23/23). One governing decision bound to `e3` (ADR-039 D3, `approved_conditional`; implemented at close, bypassed at mint); `authoritative_site: null`, `contested`. **No ratified decision names the accrual theo owner**; conflict C-1 = ADR-019 Path 1 ("DB computes theo → points at close") vs ADR-039 D3 (materialize at close) vs ADR-039 **D1 §5** ("measurement artifacts are derived, not authoritative" — the superseded ADR-068 draft never cited this). **SRL has zero loyalty terms** → any owner decision is an SRL §9.2 amendment = a real §8.3(1) gate (Phase 6). Graph vs SRM disagree on `computed_theo_cents` producer count (1 vs 3). 6 of 12 accrual surfaces have no graph representation. The pre-harness canonization strategy is a `Proposed` proposal, not governance.

**Class B (implementation reality), HEAD `ecc31747`.** 4 theo formula bodies / 8 live evaluation sites (defaults 1.5/70/10 vs 0/60/0 vs 1.5/60/10; ROUND vs floor; RAISE vs default-0; dollars vs cents). Snapshot never contains `avg_bet` → every "snapshot-first" formula reads the live column. `rpc_accrue_on_close` recomputes theo and never reads `computed_theo_cents`. Close → ledger is two transactions in two roles chained only by browser hooks with `.catch(() => {})`; the `ActiveSlipsPanel` close path never accrues; `useAccrueOnClose` has zero consumers. Points minted in one place (FLOOR); every other points surface ROUNDs; `point_multiplier` captured, applied by nothing; `loyalty_earn_config` read by nothing. `player_loyalty.current_balance` read by 6 live paths, written by 7 RPCs under 3 locking disciplines, no conserving trigger; reconcile MV + RPC dead. `rpc_snapshot_loyalty_liability` has **no caller** (June "LIVE S4" claim stale on liveness). `loyalty_outbox` has no reader; accrual emits nothing. `lib/theo.ts` has exactly one importer (Player 360 `crud.ts:21`). No reversal RPC; no `settlement_state`. 4 SQL close paths + 1 unreachable TS `move()`. 11 dead/unmounted surface rows. Full counts: register §10.

**Corrections to prior artifacts.** `LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` (L-16…L-21) does not exist in any worktree or git history — memory is its only record. L-09 (`p_staff_id`) STALE — removed. RCA "four theo sites" STALE — five plus consumer recompute. e3 recon "Approval Condition 3 still holds ADR-039 below Accepted" STALE — SRM registration exists.

## 5. Standing rulings this arc runs under

- **User directive 2026-09-17:** multi-agent orchestration is authorized for this arc (in-session `Agent()` only; no cloud triggers). One single-pass devils-advocate at Phase 4. Lead Architect under a bounded brief; skill not edited.
- **GitNexus ELEVATED (user, 2026-09-17):** index `6b8d9372` is identical to this worktree for every non-printing file, so `context/impact/trace/query/cypher` results are authoritative Class B evidence for the TS call graph (record `epistemic`); SQL functions are not symbols and `.rpc()` calls are not edges → grep for the SQL layer and every TS↔RPC boundary. Observed: `impact(upstream)` returned 0/partial for every producer; `context()` was `lower-bound` throughout — grep stayed load-bearing.
- **Folder taxonomy is the user's:** `00-authority/` · `10-requirements/` (briefs) · `30-references/` (Class A+B) · `40-deliverables/` (Class C) · `90-status/`. The user has said additional folders may be created if needed.
- **FIB non-negotiables:** never start from an existing site as the answer (§3); never let Class B become Class C silently (§6); no EXEC, migration spec, code change, graph mutation, Lane 2 grant (§17); no human gates for recon/assurance artifacts (§8.3).
- Phase 0 changed no constitutional authority; the Lane 2 case `case-e3-2026-09-15T01:36:27+00:00` stays suspended/ungranted; ADR-068 stays `Proposed`.

## 6. Operational traps

- Bash CWD drifts between calls — use absolute paths or subshells; `git -C`.
- Session rate limits kill subagents mid-run; the Phase 1 consolidator died AFTER writing both files (no loss). Check disk before re-running any agent.
- Anchor checker false-positives were fixed (Next.js `[id]`/`(group)` paths; unrooted shorthand counted as "abbreviated", `--strict` for the terminal artifact).
- Prior authority skills carried stale claims (agentic-harness-authority: 1 stale of 5). Verify skill claims before they enter an artifact.
- Memory dir is shared across all pt-2 worktrees; coordinator orientation only.

## 7. Uncommitted files (offer a WIP checkpoint on resume)

`docs/00-vision/loyalty-canonization/**` (all), `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/{90-status/E3-EXPERIMENT-LEDGER.md,README.md,20-plans-briefs/H-2-LEAD-ARCHITECT-INVOCATION-BRIEF.md,20-plans-briefs/H-2-AUTHORITY-CANDIDATE-ANALYSIS.md}`, `docs/80-adrs/ADR-068-e3-accrual-theo-authoritative-site.md`. Memory files updated: `loyalty-accrual-architecture-discovery-arc.md` (RESUME BLOCK), `e3-exec-experiment-plan.md` (CLOSURE), `loyalty-accrual-authority-audit.md` (missing-file note), `MEMORY.md` index.
