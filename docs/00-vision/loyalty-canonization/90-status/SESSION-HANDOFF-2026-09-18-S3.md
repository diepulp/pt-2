# Session Handoff — Loyalty Accrual Architecture Discovery (session 3 start)

**Written:** 2026-09-18, end of coordinator session 2, on `feat/org-graph` (worktree `trees/feat/org-graph`, HEAD `ecc31747`). **Everything below is UNCOMMITTED.**
**Supersedes:** `SESSION-HANDOFF-2026-09-18.md`, which is kept for provenance.
**Read next:** `LEDGER.md` resume brief → `PHASE-6-RULINGS.md` → terminal §0, §2, §13.

## 1. Where the arc stands

| Phase | State |
|---|---|
| 0–1 | DONE 2026-09-17 (e3 closed; evidence map + register CD-01…CD-55) |
| 2A | DONE: split-brain adjudication. No halt; S-01…S-10 dispositioned |
| 2B+3 | DONE: `40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md` (A vs B). HS-01 raised and resolved: the user reworded CR-01 §4 to say ownership ≠ meaning |
| 4 | DONE: adversarial review + revision. HG-1 and HG-2 closed by identical definitions |
| 5 | DONE: terminal `00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` (Candidate A), `ADR-DISPOSITION-MATRIX.md`, `MIGRATION-BOUNDARY.md`, `HARNESS-FINDINGS.md` (LH-01…LH-12), `ASSURANCE-REPORT.md` |
| pre-6 | `40-deliverables/CANONIZATION-FEASIBILITY-ASSESSMENT.md`: architecture sound (a consolidation, not an overhaul); feasibility HIGH; size MEDIUM (one PRD, slices S0–S4 + deferrable S5) |
| **6** | **IN PROGRESS.** H-6 and H-3 RULED; H-2, H-1, H-5, H-4 pending |

## 2. Rulings so far (full text in `PHASE-6-RULINGS.md`)

- **H-6: RATIFIED WITH CLARIFICATIONS.**
  - Points and balance are non-financial.
  - Liability falls under ADR-039 Art. 4 and Wave-1 §6.2/6.3.
  - Settled theo is an `estimated`-envelope measurement, NOT an ADR-052 fact. Wave-1 row 47 is over-broad and needs a successor amendment.
  - No outbox.
  - Completeness = settlement state + the H-4.6 gap posture.
  - H-3(c) DB trigger excluded.
  - Key distinction: **envelope authority ≠ ADR-052 class membership**.
  - RFC: `docs/02-design/RFC-LOYALTY-ACCRUAL-FACT-CLASS.md` (Accepted).
- **H-3: RATIFIED WITH CLARIFICATIONS.**
  - Accrual runs synchronously inside the settlement transaction, invoked from the one settlement routine.
  - Settlement *guarantees invocation*; LA *owns* the obligation and the disposition.
  - The human explicitly accepted the command-level cross-context write, which discharges S-09.
  - Actor = `app.actor_id` of the enclosing command, plus `settle_path`.
  - Accrual is domain-precondition total.
  - The existing ledger-plus-projection idempotency is RETAINED (it is already live).
  - Hooks and the client `rpc_accrue_on_close` are retired.
  - Owed = an invariant assertion.
  - The disposition is derived, not stored: `accrued` (including 0) | `ineligible` | `not_computable`; `abandoned` resolves per H-4.4.
  - No retro-mint unless H-4.11 allows it.
  - RFC: `docs/02-design/RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md` (Accepted).

## 3. Working method the human established (use it for every remaining H)

1. The coordinator drafts an RFC in `docs/02-design/` using RFC-001's layout (`docs/02-design/RFC-001-dual-boundary-tenancy-p1.md`), with status `Draft — for human review` and §7 Decisions Required left open.
2. Optionally, an independent check (one bounded agent), where an assumption has not been reviewed.
3. The human writes a provisional ruling file in `90-status/` (e.g. `H-3-ratification-provisional.md`).
4. The coordinator writes `90-status/H-n-ratification-review.md`, substantiating or refuting **each** correction **against the repo**, and proposing only minimal amendments.
5. The human freezes the text (via AskUserQuestion).
6. The coordinator records it in: `PHASE-6-RULINGS.md`; terminal §13 (collapsed to a pointer, keeping the terminal ≤ 200 lines and passing `check_anchors.py --strict`); `MIGRATION-BOUNDARY.md` (≤ 60 lines); RFC status + §7 struck through; the ledger; memory.

## 3a. Standing method for the remaining gates: plpgsql_check (user directive 2026-09-18)

Use `plpgsql_check` when **designing** each remaining gate (H-2, H-1, H-5, H-4), not only to check evidence afterwards. It lists which tables and functions a stored function uses, from the database's own final bodies. That replaces reconstructing 416 `CREATE OR REPLACE` definitions from migration files; the migrations stay the source of `file:line` anchors.

- **Recipe (verified 2026-09-18; nothing persists):**
  `docker exec supabase_db_pt-2 psql -U postgres -At -c "BEGIN; CREATE EXTENSION plpgsql_check; SELECT type||' '||schema||'.'||name FROM plpgsql_show_dependency_tb('public.<fn>(<argtypes>)'); ROLLBACK;"`
  Example: `rpc_accrue_on_close(uuid,uuid)` → `calculate_theo_from_snapshot`, `set_rls_context_from_staff`, `loyalty_ledger`, `player_loyalty`, `rating_slip`, `visit`.
- **Where it bears on the remaining gates:**
  - **H-2 (A vs B):** which functions read or write `computed_theo_cents` and call `calculate_theo_from_snapshot`. That shows the real producer/consumer set for settled theo under each candidate.
  - **H-1 (SRL owners):** each proposed owner's functions should touch only that owner's tables. Use the tool to prove SRM table ownership against actual function dependencies.
  - **H-5 (ADR amendments):** which functions read `policy_snapshot.loyalty` (ADR-019 D2's game parameters in the loyalty pin).
  - **H-4 (policy):** which functions each policy item's change would touch (rounding, defaults, pause), which sizes the migration boundary per item.
- **Limits (LH-12):** it shows that a function *uses* a table, not whether it reads or writes it. It can't see dynamic `EXECUTE`. It **cannot see copy-paste duplication**, so pair it with a search of function bodies for the formula's terms (the modal BFF inline formula is invisible to it). Confirm the local database matches worktree HEAD before treating a result as Class B evidence.

## 4. Remaining questions (suggested order: H-2 → H-1 → H-5 → H-4)

- **H-2: A vs B.** After H-6 and H-3, B is weak: it fails S-11 (Loyalty would compute theo for non-accruing play), needs every formula version kept evaluable, and gains nothing from the ruled mechanism. Suggested: a short decision RFC (~100 lines).
- **H-1:** the SRL §9.2 amendment: owners (settled theo → PM; points → LD via LA; balance → LD, with PR as projection) plus the vocabulary set (settled theo, in-flight estimate, theo posture, settlement state, balance vs projection, play measurement vs measurement layer, S-12).
- **H-5:** the ADR amendments A requires: ADR-019 D2 (game parameters out of the loyalty pin) and Path 1; ADR-039 D1 §5, re-read or amend (the P3-1 refutation says pre-target values are not reproducible).
- **H-4:** eleven policy items. Several are now constrained: item 4 (abandoned) also decides the H-3 disposition of `abandoned`; item 6 (pause) supplies the H-6 gap posture; item 11 is the retro-accrual horizon; item 9 is the repair path for retired `rpc_accrue_on_close` use.

## 5. Traps and lessons from this session

- **Memory has cited files that don't exist, twice.** The accrual audit L-16…L-21 and `GAP-OUTBOX-RELAY-CRON-DEVIATION.md` exist in neither the worktree nor `main`. Verify every memory-sourced path before citing it.
- **Read an ADR section to its end before claiming what it doesn't say.** The coordinator wrongly said ADR-054 D2 grants no trigger permission; `:66` does. The human caught it.
- **Wave-1 is an Accepted rulebook,** and row 47 contradicts ADR-052 R5. Look for rulebook-vs-model drift of this kind in the remaining H questions.
- **Live function bodies:** the local catalog is the most reliable source. Use `docker exec supabase_db_pt-2 psql -U postgres -At -c "select prosrc from pg_proc where proname='…'"`. Use `plpgsql_check` for dependencies (LH-12). A dependency graph misses copy-paste duplication, so also search bodies for the formula's terms.
- Bash CWD drifts; use absolute paths and `git -C`. Bound all output.
- The `financial-model-authority` skill is not installed in this session environment.

## 6. Uncommitted work (offer a WIP checkpoint commit first thing)

- `docs/00-vision/loyalty-canonization/**` (all)
- `docs/02-design/RFC-LOYALTY-ACCRUAL-FACT-CLASS.md`, `docs/02-design/RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md`
- e3 annotations under `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/`
- `docs/80-adrs/ADR-068-e3-accrual-theo-authoritative-site.md`
