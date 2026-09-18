# Phase 1 — Reconnaissance Brief (shared by all Phase 1 agents)

**Authority:** `../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md` — §6 (evidence classes), §7 (harness role), §9 (required survey + classification taxonomy), §14 Phase 1, §18 (stop conditions). Read those sections before starting.
**Coordinator:** the parent session. Agents do not halt on stop conditions; they REPORT them (final section) and the coordinator halts.
**Date:** 2026-09-17. Worktree: `/home/diepulp/projects/pt-2/trees/feat/org-graph` (branch `feat/org-graph`). All paths below are relative to it.

## Rules for every agent

1. **Read-only on the repository.** No code edits, no migrations, no commits, no graph mutation, no Lane 2 CLI writes (`grant-gate`, `emit_execution_intent`, `hand_off` are forbidden). Write exactly one output file: yours.
2. **Evidence class discipline (FIB §6).** Label every section A (governed intent) or B (implementation reality). You may add a final section "Observations and questions for Phase 2" — questions only, never "the architecture should …". Never select a site. Never treat existing code as architecture.
3. **Evidence anchors.** Every factual claim carries `path:line` (or `path:line-range`) in THIS worktree, verified with `grep -n` / `sed -n`. A prior document's claim (split-brain diagnosis, accrual audit, decay RCA, e3 pre-ADR recon, H-2 candidate analysis, canonization strategy) is cited as `[prior: <doc> §x]` and then marked one of `VERIFIED 2026-09-17`, `STALE (differs: …)`, or `NOT RE-VERIFIED (reason)`. Those prior docs date from June–September 2026; assume drift.
4. **Classification taxonomy (FIB §9), provisional.** Classify every surface you touch as exactly one of: `authoritative producer` · `subordinate computation` · `consumer` · `projection` · `control / verification surface` · `presentation-only surface` · `legacy / obsolete` · `unknown — requires adjudication`. Provide the reason in one sentence. "Provisional" means Phase 5 may reclassify.
5. **Shell safety.** The Bash CWD persists between calls: run directory-changing commands in a subshell `( cd … && … )`. Redirect any command that may print >100 lines to `/tmp/claude-1000/-home-diepulp-projects-pt-2-trees-feat-org-graph/*/scratchpad/` or `/tmp` and read selectively. Never run `npm test` / `npm run lint` unredirected.
6. **GitNexus — ELEVATED (ruling 2026-09-17, replaces the earlier "discovery accelerator only" standing).** Verified facts: the index is of commit `6b8d9372`; `main` (`d281437d`) is fully merged into this branch; the only application-code differences between the indexed commit and this worktree are 46 loyalty-**printing** files (`services/loyalty/printing/**`, `components/loyalty/*print*`, issuance panel) — **none** in the accrual, measurement, ledger, Player 360, reporting or rating-slip surface. Therefore:
   - **TypeScript layer (authoritative):** `mcp__gitnexus__context` / `impact` / `trace` / `query` / `cypher` results for callers, callees, imports and execution flows in the accrual surface ARE implementation-reality evidence and may be cited directly as `[gitnexus: context("<symbol>") — N incoming, epistemic=<exact|lower-bound>]`. Always record the `epistemic` field; when it is `lower-bound`, add the worktree grep that closes the gap. The index retains full content, so `include_content: true` gives you the source; the `path:line` anchor is then read from the worktree (line numbers are identical for non-printing files).
   - **SQL layer (worktree grep required):** migrations are indexed only as `File` nodes — SQL functions (`rpc_*`, `calculate_theo_from_snapshot`, triggers, views) are NOT symbols, and TS→RPC calls through `.rpc('<name>')` strings are NOT call-graph edges. For every SQL function and every TS↔RPC boundary, use `grep -rn` in the worktree (`grep -rn "\.rpc('rpc_x'" app services hooks lib`; last-defining migration via `grep -ln "FUNCTION .*rpc_x" supabase/migrations | sort | tail -1`).
   - **Printing surfaces:** the index is stale there; use the worktree (they are out of scope for accrual anyway, FIB §4.4).
   - **Minimum use:** every Class B agent runs `context()` on each core TS symbol in its scope and `impact(direction="upstream")` on the ones it classifies as producers/computations, and states in its output which claims rest on the graph and which on grep.
7. **Prior evidence to consume (cite, re-verify):**
   - `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/E3-PRE-ADR-RECONNAISSANCE.md` (2 producer sites, bounded)
   - `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/E3-BASELINE-FREEZE.md` (+ `e3-sgsl-envelope-at-freeze.json`)
   - `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/20-plans-briefs/H-2-AUTHORITY-CANDIDATE-ANALYSIS.md` (superseded framing — evidence only)
   - `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (L-01…L-15), `LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` (L-16…L-21), `LOYALTY-DECAY-GENEALOGY-RCA.md`, `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md`, `SYSTEM-CANON-PROPAGATION-REGISTER.yaml`
   - `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md` (Loyalty + RatingSlip + Player360 sections)
8. **Output file format.** Markdown. Frontmatter: `arc`, `phase: 1`, `agent_role`, `evidence_class`, `date`, `status: working-evidence (FIB §8.1 — not a constitutional act)`. Then a 5-line summary, then the body, then `## Provisional classification table` (one row per surface: surface · location anchor · class · reason · prior-doc cross-ref), then `## Stop-condition / hard-gate sightings (FIB §18, §8.3)` (or "none"), then `## Observations and questions for Phase 2`.
9. **Size.** Aim for 300–700 lines. Prefer tables. Do not paste large code blocks; quote at most the 3–8 lines that carry the meaning.
10. **Honesty.** If you could not reach a surface, say so under a `## Not covered` heading. An incomplete recon artifact is admissible (FIB §18); a fabricated anchor is not.

## Agent assignments

| Agent | Output file (under `30-references/`) | Class | Scope |
|---|---|---|---|
| governed-intent | `GOVERNED-INTENT-RECORD.md` | A | Live harness run + organism-graph extraction + diff vs the e3 freeze envelope; missing graph representation is itself evidence |
| adr-corpus | `ADR-DECISION-INVENTORY.md` | A | Every applicable ADR / strategy / SRM decision that constrains Loyalty accrual, with a provisional FIB §12 disposition proposal per decision |
| upstream | `recon/UPSTREAM-MEASUREMENT.md` | B | RatingSlip lifecycle, policy snapshot ownership, theo inputs, measurement timing, close / move / stale / abandoned paths |
| accrual-core | `recon/ACCRUAL-CORE.md` | B | every theo computation surface, every points computation surface, accrual RPCs / services, ledger writes, idempotency, rounding, failure behaviour, transaction boundaries |
| downstream | `recon/DOWNSTREAM-CONSUMERS.md` | B | balance derivation, projections, Player 360, dashboards, discrepancy / measurement queries, reporting (incl. shift-report PDF), APIs, outbox / event consumers, every other consumer of loyalty-accrual or theo-derived facts |

A sixth agent (consolidator) runs after these five and produces `CURRENT-STATE-ARCHITECTURE-MAP.md` and `COMPLEXITY-DUPLICATION-REGISTER.md`. It does not re-do reconnaissance.
