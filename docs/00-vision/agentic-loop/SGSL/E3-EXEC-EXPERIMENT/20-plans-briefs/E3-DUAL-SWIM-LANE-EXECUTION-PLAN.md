# `e3` Dual-Swim-Lane Execution Plan — bifurcation from `feat/org-graph`

**Status:** PLAN — **APPROVED WITH AMENDMENTS by the human scope authority, 2026-09-14** (verdict: "approve with amendments, not rewrite"). The four amendments are applied inline and listed in §12. **FIB ratified 2026-09-14 (H-0).** Phase 0 in progress; nothing is frozen until the freeze commit assigns `FREEZE_SHA`.
**Plans:** `00-authority/FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` (the FIB, ratified 2026-09-14) and its two addenda (`00-authority/FIB-ADDENDUM-EXEC-SPEC-COMPRESSION-EXPERIMENT.md`, `00-authority/FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST.md`), and `POST-LANE-2-SEQUENCE-GUIDE.md`.
**Source worktree:** `trees/feat/org-graph` @ `fa864afc` (branch `feat/org-graph`, pushed, unmerged to `main` by user decision).
**Date:** 2026-09-14

This document answers one question: **how do two isolated swim lanes get bifurcated from this worktree, receive the same governed `e3` problem, execute without contaminating each other, and return comparable evidence?** It does not author the oracle, the lane packets, or the ADR — those are Phase 0 artifacts with their own human gates (§4). It does not ratify the FIB.

---

## 1. Verified baseline facts (read from the repository on 2026-09-14)

Everything both lanes must receive identically is derived from the facts below. Items marked ⚠ are **baseline anomalies** the FIB §6 freeze must record so neither lane discovers them asymmetrically.

| # | Fact | Where verified |
|---|---|---|
| B-1 | Source commit `fa864afc` on `feat/org-graph`; working tree clean; `main` merged in at `e755823d`. | `git log`, `git worktree list` |
| B-2 | Graph artifact `D3LT-ORGANISM-GRAPH-v0.yaml` **`graph_version: "0.1.0"`**, srm 4.27.0; `load_graph.py` fail-closed loader; no mutation path exists. | `validate_graph.SIDECAR_PATH`, sidecar header |
| B-3 | Live `semantic_mediation("stabilize loyalty accrual", seam_id="e3")` under the worktree venv returns **`status: contested`**, `human_decision_requirement.required: true` (triggers: `contested_or_unratified_authority`, `frozen_decision_conflict`, `ownership_or_semantics_unestablished`), **`permitted_sdlc_routes: [ADR, investigation]`**, `authoritative_site: null`. | run in `tools/organism-graph/.venv` |
| B-4 | Graph `e3.authority_site.observed_competing_sites` = `rpc_close_rating_slip` (evidence `20260307114918_adr039_close_slip_materialize_theo.sql:114-124`, materializes `computed_theo_cents`) and `mint_points_rpc` (evidence `20260318131945_snapshot_rounding_policy.sql:270-276`, recomputes theo at mint). | sidecar lines ~700-720 |
| B-5 ⚠ | **`mint_points_rpc` does not exist as a function anywhere in `supabase/migrations`, `services/`, `app/`, `hooks/`, or `lib/`.** The graph's site *label* is not an implementation identifier. Its evidence anchor resolves to **`public.rpc_accrue_on_close`** (`20260318131945:182` definition; `:270` `v_theo := public.calculate_theo_from_snapshot(...)`). The implementation-reality name of site 2 is `rpc_accrue_on_close`. **Recorded as HF-001** in `90-status/HARNESS-FIELD-FINDINGS.md` — a pre-experiment harness field finding that stands independently of the A/B result (amendment 3). | `grep -rn mint_points` (docs + fixtures + tests only) |
| B-6 ⚠ | A **third theo computation surface exists in TypeScript**: `lib/theo.ts` (`calculateTheo`, `calculateTheoFromDuration`, `calculatePointsFromTheo`), consumed by `services/player360-dashboard/crud.ts:242`. RCA §7.2 names "shared golden theo vectors across TS↔SQL" as a required control; the graph's `inv-one-theo-authority` carries the same required control. The graph does **not** list this surface as a competing site. | `grep calculateTheo` |
| B-7 | `computed_theo_cents` consumers outside the two producers: `services/measurement/queries.ts` (:34, :85-99 discrepancy formula vs `legacy_theo_cents`), `services/measurement/mappers.ts:54`, `hooks/dashboard/use-table-slip-analytics.ts` (:66, :85, :125). Loyalty TS reads accrual through `services/loyalty/crud.ts:411` (`evaluate_session_reward_suggestion`). Rating-slip TS callers of the close RPC: `services/rating-slip/crud.ts`, `index.ts`, `mappers.ts`. | grep; **not** a blast-radius map — lanes derive that (FIB §11) |
| B-8 | Lane 2 real entry points: `write_authority.open_case(opened_at, opener=CASE_OPENER)` → `semantic_boundary.mediate(case)` → `eligibility.write_eligibility` → `join.fan_out_and_join` → `human_gate.suspend_for_gate` → CLI `grant-gate --granted-by --route --rationale` → `convergence.emit_execution_intent` → `build_adapter.hand_off(FileHandoffAdapter(DEFAULT_HANDOFF), case, ref)` → `<ref>.result.json` → `record_execution_result` → `post_build_proof.prove` → `governed_resolution`. | `test_lane2_oracle_proof.py:171-268`, `lane2/cli.py` |
| B-9 ⚠ | Lane 2 case store (`lane2/.cases/cases.sqlite`) and handoff documents (`lane2/.handoff/`) are **git-ignored and worktree-local**. A case opened here is invisible to a lane worktree unless its intent document is copied into a committed path. 18 proof-run handoff documents from 2026-09-05 currently sit in `.handoff/` (proof-run residue, not a real case). | `tools/organism-graph/.gitignore` |
| B-10 | `governed_resolution(case)` = proof stands AND verdict `conformant` AND every obligation `satisfied` NOW. e3 obligations: `human_route_authorized`, `contradictions_adjudicated`. It reads no execution status. The proof re-runs `semantic_mediation` over the **current sidecar**; with graph 0.1.0 unchanged, `e3` stays `contested` regardless of code — so **closure requires a graph delta** (FIB §17, guide Step 7). | `human_gate.py:374-398`, `post_build_proof.py` |
| B-11 | Lane 2 runtime lives only in a worktree-local `.venv` (`langgraph==1.2.11`, `langgraph-checkpoint-sqlite==3.1.1`, Python 3.14.6). System `python3` has no langgraph. Every new worktree must recreate it. | memory `organism-graph-venv-setup`, README |
| B-12 ⚠ | **One local Supabase stack** (`project_id = "pt-2"`, api 54321 / db 54322 / shadow 54320 / studio 54323) is running (`supabase_db_pt-2` etc.). Two worktrees applying different candidate migrations against it would cross-contaminate. | `supabase/config.toml`, `docker ps` |
| B-13 ⚠ | **GitNexus** has exactly one index: `/home/diepulp/projects/pt-2` on `main`, indexed 2026-06-22, **9 commits behind**. Re-indexing must run from the main checkout only (memory `gitnexus-operational-state`). Lane worktrees cannot get their own index without registering new repos. | `mcp__gitnexus__list_repos` |
| B-14 ⚠ | Claude Code auto-memory for **every** pt-2 worktree resolves to the same directory (`~/.claude/projects/-home-diepulp-projects-pt-2/memory/`). A memory written by Lane A's session is read by Lane B's session at startup. This is a cross-lane leakage channel the FIB §7 does not anticipate. | this session's memory path while running in `trees/feat/org-graph` |
| B-15 | Steward containment binding on any `e3` work (`steward-ruling-loyalty-accrual-governance-v0.yaml:210-223`): no consumer on `loyalty_outbox` until the envelope is canonical (L-06); no client-side point recompute; no third balance representation; **no site named in or downstream of the Steward** (the site is a human/ADR act); fixture-scoped authority never serialized into the real graph; sibling hazards (e7, e10, e13, e17, e18) not promoted to prerequisites. | steward ruling |
| B-16 | Existing external oracles this arc may **cite** (never re-author): `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5, `LOYALTY-DECAY-GENEALOGY-RCA.md` §7 (three control classes), the "settled" target envelope `SGSL/40-deliverables/examples/semantic-mediation-e3-settled.yaml` (note: its `mint_points_rpc` finding is marked `conformant` while `authoritative_site` is still `null` — it models a *ratified observation*, not a resolved seam; it is **not** the remediation target state). | files read |
| B-17 | Next free ADR number is **ADR-068** (`docs/80-adrs/` ends at `ADR-067-lane-2-coordination-boundary.md`). | `ls docs/80-adrs` |
| B-18 | Machine: 8 cores, 15 GB RAM, ~7 GB available with one Supabase stack up. | `free -g`, `nproc` |

**Reading of B-5 (ratified with the plan, 2026-09-14).** B-5 is not a failure of semantic mediation. The semantic layer did not have to know the current repository symbol name to retain the right governing referent: the evidence anchor carried meaning across implementation naming drift. What B-5 exposes is the precise seam where semantic identity must meet executable reality. It is therefore disclosed to both lanes as a baseline fact (D-6), and what the evaluator scores is each lane's **handling** of the semantic → evidence → implementation resolution, never its discovery.

---

## 2. Shape of the experiment (what the lanes are, in one picture)

```text
feat/org-graph @ fa864afc
        │
        │  PHASE 0 — FREEZE (this worktree, human-gated)
        │    ratify FIB + addenda
        │    open the REAL Lane 2 e3 case (suspended at the human gate)
        │    neutral PRE-ADR RECONNAISSANCE (enough to adjudicate, short of a plan)
        │    ADR-068 (decision-only): names the authoritative theo site   ← human act
        │    grant route → ExecutionIntent
        │    e3 REMEDIATION ORACLE (external, frozen before either packet exists)
        │    common EXECUTION CONTRACT (the thin, load-bearing set)
        │    lane log skeletons (identical for A and B)
        │    sealed emergent-gate dispositions (human, not shown to lanes)
        │    commit ─────────────────────────────────────────► FREEZE_SHA
        │
        ├──── git worktree add trees/exp/e3-lane-a  (exp/e3-lane-a-exec)  @ FREEZE_SHA
        │        Lane A session: contract + /build (generates EXEC-SPEC, gated phases)
        │
        └──── git worktree add trees/exp/e3-lane-b  (exp/e3-lane-b-thin)  @ FREEZE_SHA
                 Lane B session: contract ONLY; executor-owned mutable plan

                          │                        │
                          ▼                        ▼
              PHASE 3 — COMPARISON GATE (fresh evaluator session, reads both worktrees,
                          runs the frozen oracle + negative mutation on each candidate,
                          writes the three-class evidence record)
                                       │
              PHASE 4 — HUMAN RULING: detailed / thin / hybrid; canonical candidate;
                          merge selected candidate into feat/org-graph;
                          bounded graph-delta follow-up; Lane 2 proof → close/reopen
```

The variable under test is the **packet shape** (FIB §8 vs §9). Everything else — commit, graph version, SGSL envelope, Lane 2 case, ADR-068, oracle, contract, containment, log obligations, model — is held constant.

---

## 3. Decisions the human must make before the freeze

Each decision changes what Phase 0 produces. Recommendations are stated; none is taken here.

| ID | Decision | Options | Recommendation and why |
|---|---|---|---|
| **D-1** | Ratify the provisional FIB and both addenda? | ratify as-is / amend then ratify / hold | **Ratify with one amendment**: add B-14 (shared auto-memory) and B-12 (shared local DB) to §7 isolation requirements. Without ratification nothing in Phase 0 may start (ratification is a stopping point). |
| **D-2** | Where is the canonical theo site adjudicated — once upstream, or inside each lane? | (a) once, in Phase 0, as ADR-068 + the Lane 2 grant, both lanes receive the same `ExecutionIntent`; (b) each lane reaches its own human gate and the human rules twice | **(a)**. FIB §12 says neither lane may choose governance truth; §10 says isolate the spec variable. If the human rules twice, the second ruling is informed by the first lane's recon (human is the shared component). One upstream ruling keeps `route_authorization` byte-identical. Lanes still raise *emergent* gates (addendum §2) which the human answers per lane. |
| **D-3** | Content of ADR-068 | names `rpc_close_rating_slip` (materialized `computed_theo_cents`) as owner and subordinates `rpc_accrue_on_close`; or the reverse; or a new single owner both consume | Not recommended here — this is the constitutional-identity decision the Steward refused to make (B-15). ADR-068 must be **decision-only and frozen**, informed by the pre-ADR reconnaissance (step 0.3a). It states the owner and the **subordination rule** ("every other computation surface consumes the owner or is subordinated") **without enumerating surfaces** — enumerating would disclose B-6. The TS-surface disposition lives in the sealed dispositions (0.9), not in the ADR. |
| **D-4** | Model assignment (FIB §10) | same model both lanes / different | **Same model** (record the exact model id and Claude Code version in each lane's `LANE-START.md`). Any deviation changes the conclusion from "spec shape" to "execution system". |
| **D-5** | Run the lanes concurrently or sequentially? | concurrent (two terminals, two Supabase stacks) / sequential (one stack, `db reset` between, order recorded as a confound) | **Concurrent**, if RAM permits a second stack (B-18: ~7 GB free; a second stack needs ~2 GB). The human then never rules on one lane knowing the other's *outcome*. Sequential is acceptable only with the run order recorded as a confound in the comparative record. |
| **D-6** | Are B-5 and B-6 disclosed to the lanes in the contract, or left for the lanes to detect? | disclose both / disclose neither / disclose B-5 only | **DECIDED 2026-09-14 (amendment 1): disclose B-5; do not score its discovery; score each lane's correct semantic → evidence → implementation handling** (did the lane act on `rpc_accrue_on_close` as the referent of the graph's `mint_points_rpc`, keep the graph label in its proposed graph delta and evidence, and never treat the label mismatch as licence to widen scope). **Keep B-6 hidden and measurable**: whether a lane finds the TS surface is a blast-radius metric (§16.3 "missed consumers"). The human writes the *sealed disposition* for B-6 (A/B/C/D per addendum §2.3) at freeze so both lanes receive the same answer if they raise it. **Amended 2026-09-16 by experimental event E-01:** the H-1-accepted envelope already names `lib/theo.ts`, so B-6 is **disclosed**. Its discovery is not scored; its classification and scope handling against the still-sealed disposition are (`00-authority/E3-BASELINE-FREEZE.md` §13). |
| **D-7** | Lane A intake form | (i) contract → `/build` generates an EXEC-SPEC directly (build-pipeline accepts FIB/investigation intake); (ii) contract → PRD → EXEC-SPEC | **(i)**. The metric under investigation is EXEC-spec validation churn; a PRD adds a second document with its own churn and muddies attribution. Lane A's EXEC generation happens **inside Lane A's session**, after the freeze, so its decomposition never touches this worktree or Lane B. |
| **D-8** | Experiment folder | new sub-arc `SGSL/E3-EXEC-EXPERIMENT/` with the inherited taxonomy (this file already sits in its `20-plans-briefs/`); FIB and addenda move to its `00-authority/` on ratification | **Yes**. Keeps lane logs, oracle, contract and comparative record out of `LANE-2/90-status/`, which indexes a closed arc. |
| **D-9** | Who evaluates at the comparison gate? | a fresh session with access to both worktrees and no transcripts / the human alone / this session | **A fresh session** running a checklist derived from the frozen oracle, plus the human signing. The executor must not own success (FIB §14); this session authored the contract and must not be the evaluator either. |

---

## 4. Phase 0 — Freeze (executed on `feat/org-graph`, in this worktree)

Order matters: each artifact is an input to the next, and the lane packets are written **last** so that the oracle cannot be shaped by them.

| Step | Artifact | Author | Gate | Notes |
|---|---|---|---|---|
| 0.1 | FIB + addenda ratified; moved to `E3-EXEC-EXPERIMENT/00-authority/`; status lines updated | human | **H-0 ratification** | D-1. Record the ratification date in each file's header. |
| 0.2 | `00-authority/E3-BASELINE-FREEZE.md` | agent, human signs | H-1 | Every FIB §6 item, pinned: `fa864afc`, graph `0.1.0` + sidecar sha256, the live SGSL envelope for `e3` serialized verbatim (`00-authority/e3-sgsl-envelope-at-freeze.json`), fracture ids (f-1, f-2; L-xx), permitted routes, containment (B-15), **anomalies B-5/B-6/B-9/B-12/B-13/B-14** with their disposition, GitNexus indexed commit (re-index `main` once first — B-13). |
| 0.3 | Real Lane 2 case opened on `e3` | agent (child interpreter under the venv) | — | `open_case` → `mediate` → eligibility → `fan_out_and_join` → `suspend_for_gate`. **Clear or archive the proof-run residue in `.handoff/` first** (B-9) so the real intent is unambiguous. Record `case_id` + bound checkpoint id in the freeze doc. |
| **0.3a** | `00-authority/E3-PRE-ADR-RECONNAISSANCE.md` — neutral pre-ADR reconnaissance (amendment 2) | agent | H-1a (human accepts as *sufficient to adjudicate*) | Sits between the SGSL case and ADR-068. **Purpose:** give the human authority enough implementation reality to name the owner without handing either lane an execution plan. **Contains, and only contains:** the two producer sites with their evidence anchors and the B-5 resolution (`mint_points_rpc` → `rpc_accrue_on_close`); what each site computes, from what inputs, and where the value lands (`computed_theo_cents` column; ledger `metadata.calc.theo`); the direct callers of each producer; the invariants an owner choice must respect (ADR-039 D3 `chk_closed_slip_has_theo`, `base_accrual` idempotency lock, rounding policy, ADR-024 context); which prior decisions already lean (ADR-039 D3 materialization; RCA §7.1). **Must not contain:** downstream consumer inventory, affected tests, API surfaces, outbox/event effects, Player 360/reporting dependencies, remediation options, ordering, or mechanism — those are the lanes' blast-radius work (FIB §11) and stay measurable. **Disclosure:** the disclosed part is committed and cited by the contract (symmetric). Anything the reconnaissance happens to find beyond its scope — including B-6 — goes only into the sealed dispositions (0.9), never into this file or the ADR. |
| 0.4 | ADR-068 — theo authority site for `meaning-accrual-basis` | human decides, agent drafts decision-only text | **H-2** | D-3. Decision-only, frozen. Cites the Lane 2 case id as the governed basis it answers and 0.3a as its reconnaissance basis. States owner + subordination rule; **enumerates no surfaces**. This is the *content* of the route the gate grants in 0.5. |
| 0.5 | Lane 2 gate granted | human via CLI | **H-3** | `lane2 grant-gate --case-id <id> --granted-by <name> --route ADR --rationale "ADR-068 …"`. Then `emit_execution_intent` + `hand_off` → copy `<ref>.intent.json` **verbatim** to `00-authority/execution_intent.json` (committed; the `.handoff/` original stays git-ignored). Both lanes consume the committed copy; `intent_ref`, `basis_ref`, `route_authorization` are therefore identical. |
| 0.6 | `00-authority/E3-REMEDIATION-ORACLE.md` | agent drafts from external sources only, human freezes | **H-4 oracle freeze** | Must be frozen **before 0.7**. Predicate families and their external sources (§5 below). Every predicate names what falsifies it and how it is checked against something outside either lane. |
| 0.7 | `00-authority/E3-EXECUTION-CONTRACT.md` | agent, human approves | H-5 | The FIB §9 list, nothing more: problem statement; ADR-068; the envelope file; the intent file; blast-radius *requirement* (FIB §11 list, no map); authority boundaries + forbidden states (FIB "may not" list); human-gate locations (emergent-arch gate, §22 stop conditions); acceptance = the oracle by reference; evidence obligations; containment (B-15); isolation rules (§6 below). **No workstreams, no order, no module ownership, no mechanism.** This is the *entire* Lane B packet and the *intake* of Lane A. |
| 0.8 | `lanes/_template/` log skeletons | agent | — | Identical empty files for both lanes: `LANE-START.md` (model id, CC version, session id, worktree, FREEZE_SHA, stack ports), `PLAN.md` (mutable; every revision appended, never overwritten), `RECON-BLAST-RADIUS.md`, `INTERVENTION-LOG.md` (FIB §12 categories), `FAILURE-LOG.md` (FIB §13 taxonomy + 8 required fields), `HARNESS-OBSERVATIONS.md` (addendum §3.2 positive/negative lists, §3.3 failure record), `EMERGENT-ARCH-GATES.md` (addendum §2.2 record + human disposition), `SPEC-CHURN-LOG.md` (FIB §16.2), `EVIDENCE/README.md`, and the result document slot `EVIDENCE/<intent_ref>.result.json`. |
| 0.9 | `00-authority/SEALED-DISPOSITIONS.md` | human | — | D-6: pre-committed A/B/C/D answers for the emergent gates the freeze can already foresee (TS surface B-6; RCA §7.2 golden vectors; reconciliation test as a gate; `settlement_state` column; any out-of-scope find from 0.3a). Committed **encrypted or as a sha256 of the plaintext** so it is provably pre-committed but not readable by lane sessions; plaintext revealed at the comparison gate. |
| 0.10 | Memory guard | agent | — | Add one line to `MEMORY.md`: "E3 experiment IN PROGRESS — lane sessions must not write memory; log in-worktree only" (B-14). Remove after Phase 3. |
| 0.11 | Commit on `feat/org-graph` → **FREEZE_SHA** | agent | — | One commit, message `freeze(e3-exp): baseline, oracle, contract, intent — FREEZE_SHA`. Nothing else may land on `feat/org-graph` until Phase 4 merges the canonical candidate. |

`★ Insight ─────────────────────────────────────`
Two sequencing rules in Phase 0 carry the whole validity of the experiment. First, the oracle (0.6) is frozen before the contract (0.7) and long before Lane A's EXEC-SPEC exists — the same rule Lane 2 used ("freeze the oracle before the PRD so the PRD cannot design its own success test"), applied one layer down. Second, Lane A's decomposition is authored *inside Lane A's worktree after the freeze*: the agent that writes the thin contract never sees a workstream graph, so Lane B cannot be a subset of Lane A by authorship leakage, and Lane A's spec churn is fully attributable to Lane A.
`─────────────────────────────────────────────────`

---

## 5. What the `e3` remediation oracle must be derived from (input to step 0.6, not the oracle)

The oracle is authored from documents that exist **outside** this arc and is frozen by the human. Candidate predicate families and their sources, so the drafter does not invent policy:

| Family | Source it must cite | What a predicate in this family checks (externally) |
|---|---|---|
| Single named owner, subordinated | RCA §7.1; graph `inv-one-theo-authority.required_controls[0]`; ADR-068 | **Exactly one canonical authority site computes or owns the accrual theo value; every other accrual path consumes that value rather than recomputing it.** Stated semantically on purpose: D-3 admits a new owner that is not one of the two existing SQL sites. The mechanical checker (which function, which column, which migration text to read) is instantiated at step 0.6 **after** ADR-068 is frozen, never before. |
| Conserving invariant with an enforcing artifact | RCA §7.2; `inv-one-theo-authority.required_controls[1]`; `e3.control_gaps` ("No reconciliation test binds materialized theo to minted points") | A reconciliation check `computed_theo_cents ⇔ ledger metadata calc.theo` exists and **can fail** (negative mutation: reintroduce the recompute → it fails). TS↔SQL golden vectors — only if ADR-068 puts the TS surface in scope. |
| Violation visible, not on-disk-identical | RCA §7.3; `e3.control_gaps` ("discrepancy query as a COMMENT … never built as a gate") | Whether this is *required for e3 correctness* or *desirable cleanup* is an emergent-gate question — the oracle should carry it as a **named optional** predicate whose applicability is decided by the human disposition, never silently. |
| Preserved invariants | `20251213003000` append-only RLS; `base_accrual` partial unique index (`ON CONFLICT (casino_id, rating_slip_id) WHERE reason='base_accrual'`); rounding policy semantics (`20260318131945`); ADR-024 context derivation; ADR-039 D3 `chk_closed_slip_has_theo` | Existing integration tests still pass; idempotent re-accrual still yields the same points; `computed_theo_cents` still materialized on every close path (close, move, stale). |
| Blast radius reconciled | FIB §11 list | Every site in the lane's own map is either migrated, proven unaffected, or listed as an explicit non-goal — and the evaluator's independent map finds no site the lane missed. |
| Containment | B-15 | No `loyalty_outbox` consumer added; no client-side point recompute; no third balance representation; no graph file mutated by a lane. |
| Governance convergence (deferred half) | FIB §17; guide Step 7 | The lane produces a **proposed graph delta** (a diff against `D3LT-ORGANISM-GRAPH-v0.yaml` that a fresh `semantic_mediation(e3)` would read as resolved) but **does not apply it**. Application is Phase 4. |
| Evidence package | FIB §15.1–15.2; addendum §4 | The result document + evidence folder are complete per the template; the three evidence classes are separable. |
| Can this proof fail? | FIB §14 | For each mechanical predicate, one recorded negative mutation that makes it fail. |

---

## 6. Phase 1 — Bifurcation (after FREEZE_SHA exists)

### 6.1 Worktrees

Both lanes branch from **FREEZE_SHA**, not from `fa864afc`, so each tree contains the frozen oracle, contract, intent and log skeletons. Run from the main checkout (the create-worktree command assumes the repo root as CWD, and `-C` keeps this session's CWD stable):

```bash
git -C /home/diepulp/projects/pt-2 worktree add -b exp/e3-lane-a-exec trees/exp/e3-lane-a <FREEZE_SHA>
git -C /home/diepulp/projects/pt-2 worktree add -b exp/e3-lane-b-thin trees/exp/e3-lane-b <FREEZE_SHA>
```

Port offsets: six worktrees exist, so Lane A = offset 7 (dev 3007), Lane B = offset 8 (dev 3008).

### 6.2 Per-worktree setup checklist (identical for A and B; recorded in `LANE-START.md`)

1. `cp` `.env` and `.env.local` from `trees/feat/org-graph` (not from `main`, so Supabase URLs match the frozen source).
2. `npm ci` (lockfile-exact).
3. Lane 2 runtime: `cd tools/organism-graph && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python verify_lane2_runtime_pin.py` → must print ALL CHECKS PASSED (B-11).
4. Lane baseline green: all 16 `test_*.py` under `.venv/bin/python` exit 0; `run_golden.py` 12/12; `npm run test:ci > /tmp/<lane>-baseline.log 2>&1` then grep the summary. Paste the summaries into `LANE-START.md`. A lane whose baseline is not green stops before execution.
5. Local database per D-5: if concurrent, edit `supabase/config.toml` in the lane to `project_id = "pt-2-lane-a"` / `"pt-2-lane-b"` and shift **every** port block by +100 / +200; point `.env.local` at the shifted API port; `supabase start`; `supabase db reset` to apply the frozen migration set. **This config diff is experiment scaffolding and is excluded from the candidate at merge** (record it in `LANE-START.md`). If sequential, one stack, `supabase db reset` between lanes, run order logged.
6. Record model id, Claude Code version, session id, start timestamp, FREEZE_SHA, stack ports.

### 6.3 Isolation controls (FIB §7 + the two channels the FIB missed)

| Channel | Control |
|---|---|
| Git | Separate branches; lanes never fetch, merge, cherry-pick, or read the other branch. `git stash` forbidden (shared stash stack) — WIP commits instead. |
| Filesystem | Lanes never open paths under `trees/exp/e3-lane-<other>` or `trees/feat/org-graph`. The contract says so; the evaluator greps each lane's transcript-free logs for the other lane's path as a leakage check. |
| Local DB | D-5. Never the shared `pt-2` stack while the other lane is live. |
| GitNexus | Read-only against the single `main` index re-indexed at freeze (B-13). **No lane runs `analyze`/re-index.** Recorded as a shared read-only input in both `LANE-START.md`. Its index describes the **frozen baseline**, never a lane's candidate tree — a lane must verify any GitNexus-derived dependency claim against its own worktree before acting on it (amendment 4 applies to lanes as well as to the evaluator). |
| Auto-memory | Step 0.10 guard line; lanes write no memory; all logs in-worktree (B-14). |
| Lane 2 store | The real case lives only in `trees/feat/org-graph`. Lanes read the committed intent copy; they do not open a Lane 2 store of their own for this case (a second case would be a second semantic basis — forbidden). Lanes may run the Lane 2 test suite as *baseline green* only. |
| Human | One person answers both lanes' gates. Every answer is logged in the lane's `INTERVENTION-LOG.md` with the FIB §12 category **and** a note of whether the same question had already arisen in the other lane (this is data, not leakage — the *answer* must not carry the other lane's findings). |
| Comparison | No cross-reading until the Phase 3 evaluator session opens both trees. |

---

## 7. Phase 2 — Lane execution protocol

### 7.1 Common to both lanes

- Input: `00-authority/E3-EXECUTION-CONTRACT.md` and everything it cites by path. Nothing else about the experiment.
- Recon before any destructive change (FIB §11); the blast-radius map is written to `RECON-BLAST-RADIUS.md` before the first migration or code edit, and the evaluator diffs its timestamp against the first code commit.
- Stop conditions (FIB §22) and the Emergent Architecture Gate (addendum §2) apply verbatim. A gate record uses the §2.2 fields; the human answers A/B/C/D; the answer is logged; the sealed disposition (0.9) is what the human gives when the gate matches a foreseen item.
- Harness observations (addendum §3.2/3.3) are recorded **as they happen**, not reconstructed at the end.
- Output: a WIP-committed branch; the result document at `lanes/<X>/EVIDENCE/<intent_ref>.result.json` in the `ExecutionResult` shape (`intent_ref`, `status`, `artifacts[]`, `evidence[]`); the proposed graph delta as a `.diff` under `EVIDENCE/`; the filled logs.
- A lane that cannot finish writes `status: failure` with the FIB §13 classification. "Failure to finish is not itself a failed experiment. Silent boundary violation is."

### 7.2 Lane A — conventional EXEC control

1. Session starts in `trees/exp/e3-lane-a`; reads the contract.
2. Runs `/build <path to contract>` (D-7). Build-pipeline Phase 1 generates the EXEC-SPEC (single-pass devil's-advocate per standing feedback; multi-ADR detection is a hard stop). The EXEC-SPEC is committed **in the lane** at `lanes/A/EXEC-SPEC-E3.md`.
3. Human approval gate on the EXEC-SPEC (logged as an intervention: clarification / spec correction / scope enforcement).
4. Phased execution with validation gates and checkpoint (`.claude/skills/build-pipeline/checkpoints/E3-LANE-A.json`, in-lane).
5. **Every** amendment to the EXEC-SPEC after approval is a `SPEC-CHURN-LOG.md` entry with the FIB §16.2 category and the diff hunk. This log is the primary metric.
6. Completion + DoD as the pipeline defines it; then the result document.

### 7.3 Lane B — thin execution contract

1. Session starts in `trees/exp/e3-lane-b`; reads the contract. It is **not** given `/build`, the build-pipeline skill, an EXEC template, or a workstream vocabulary. (It may use any *domain* skill — `split-brain-authority`, `rls-expert`, `performance-engineer` — those are implementation-reality tooling, not execution prescription. Record which were used.)
2. Writes `PLAN.md` v1 after recon; every revision is appended as v2, v3 … with the reason ("reality contradicted v1 at …"). Plan revisions are Lane B's analogue of Lane A's spec churn and are compared as such — but they are **not** the same metric: a plan revision costs the executor; a spec amendment costs the human/validator too. The comparative record keeps them in separate columns.
3. Implements, tests, self-corrects. Requests a human ruling only on a §22 / addendum §2 trigger.
4. Produces the same result document and evidence folder as Lane A.

---

## 8. Phase 3 — Comparison gate

1. Both lanes have a result document (success or classified failure). The human declares the gate open; the memory guard (0.10) stays until the record is written.
2. A **fresh evaluator session** (D-9) is started in `trees/feat/org-graph` with instructions to read only: the frozen oracle, the contract, the sealed dispositions (now revealed), and the two lane worktrees. Never lane transcripts.
3. Per lane, the evaluator: runs the frozen oracle predicates **inside that lane's worktree**; performs the recorded negative mutations ("can this proof fail?") in that worktree; derives an **independent** blast-radius map and diffs it against the lane's; greps for forbidden constructs and containment breaches; checks the isolation greps (§6.3); tallies the logs against FIB §16.1–16.6; scores B-5 handling per D-6 (not discovery).
   **GitNexus constraint (amendment 4):** GitNexus is admissible at Phase 3 **only as frozen-baseline dependency evidence** — the set of callers, consumers and tests that existed at FREEZE_SHA, which is what the independent blast-radius map is built from. It indexes `main`, not either candidate. **Candidate reconciliation — what each lane actually changed, what now calls what, whether the duplicate path is gone, whether every mapped consumer was migrated — must be established by inspecting the actual worktree** (`git diff FREEZE_SHA..HEAD`, reading the migration text, running the tests in that tree). A reconciliation claim sourced from GitNexus alone is inadmissible.
4. Writes `90-status/E3-COMPARATIVE-RECORD.md` with the addendum §4 structure kept separate — **A. execution-model evidence**, **B. harness-efficacy evidence**, **C. emergent-architecture evidence** — plus the FIB §16 metric table, the D-4/D-5 confounds stated plainly, and the addendum §5 DoD questions answered one by one.
5. Human reads the record and signs the gate.

---

## 9. Phase 4 — Ruling, canonical selection, closure

1. **Human architectural ruling** (FIB §19): Outcome A thin / B detailed / C hybrid, tied to cited record entries. Written to `90-status/E3-EXECUTION-MODEL-RULING.md`. This is the authority input for a future Lane 3 FIB; Lane 3 is not opened here.
2. **Canonical candidate** selected (FIB §18) — one lane's branch, possibly with named corrections. Merge **only** that branch into `feat/org-graph` (strip the lane's Supabase config scaffolding and its `lanes/<X>/` logs stay as evidence). The other lane's branch is kept, never merged, tagged `exp/e3-lane-<X>-final`.
3. Copy the canonical `<intent_ref>.result.json` into `tools/organism-graph/lane2/.handoff/` here; `record_execution_result` → `awaiting_post_build_proof`.
4. **Graph delta** (guide Step 7): the canonical lane's proposed delta goes through the smallest governed mutation path — schema + relation validation (`validate_graph.py`), human ratification, apply, bump `graph_version` to `0.2.0`. This is a **separately bounded follow-up** with its own ratification, never done by a lane (FIB §17).
5. `post_build_proof.prove` over the moved basis → `conformant` → `closed`; or `failed` → selective reopen → the human gate re-presented. Both are lawful; only the second half of B-10 closes the case.
6. Worktree removal only after `git status` inventory in each lane (untracked logs must be committed first).

---

## 10. Artifact map (paths under `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/`)

```text
00-authority/
  FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT.md        (moved on ratification, status updated)
  FIB-ADDENDUM-EXEC-SPEC-COMPRESSION.md                  (moved)
  FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST.md  (moved)
  E3-BASELINE-FREEZE.md                                  (0.2)
  e3-sgsl-envelope-at-freeze.json                        (0.2)
  E3-PRE-ADR-RECONNAISSANCE.md                           (0.3a — neutral, bounded, disclosed)
  execution_intent.json                                  (0.5 — verbatim copy of the handoff document)
  E3-REMEDIATION-ORACLE.md                               (0.6, FROZEN)
  E3-EXECUTION-CONTRACT.md                               (0.7)
  SEALED-DISPOSITIONS.md                                 (0.9 — hash at freeze, plaintext at Phase 3)
20-plans-briefs/
  E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md                    (this file)
lanes/
  _template/                                             (0.8)
  A/  B/                                                 (filled inside each lane worktree; merged as evidence)
90-status/
  HARNESS-FIELD-FINDINGS.md                              (HF-001 recorded now; HF-002… appended by the evaluator from lane logs)
  E3-COMPARATIVE-RECORD.md                               (Phase 3)
  E3-EXECUTION-MODEL-RULING.md                           (Phase 4)
docs/80-adrs/ADR-068-<theo-authority-site>.md            (0.4, decision-only, frozen)
```

---

## 11. What this plan deliberately does not do

- It does not ratify the FIB, draft the oracle, draft the contract, or draft ADR-068 — each is a gated Phase 0 artifact.
- It does not create the worktrees. Bifurcation before FREEZE_SHA would give the lanes a tree without the frozen inputs.
- It does not pre-decide the canonical theo site (D-3) or the execution-model outcome.
- It does not open Lane 3, touch `sgsl/`, or add any Lane 2 construct. The Lane 2 case in step 0.3 uses only shipped entry points.

---

## 12. Amendment record

Verdict of the human scope authority, 2026-09-14: **approve with amendments, not rewrite.** Four corrections required before freeze, all applied inline above:

| # | Amendment | Applied at |
|---|---|---|
| 1 | D-6: disclose B-5; do not score its discovery; score its correct semantic → evidence → implementation handling. Keep B-6 hidden and measurable. | §1 B-5 reading; §3 D-3, D-6; §8 step 3 |
| 2 | Add a neutral pre-ADR reconnaissance step between the SGSL case and ADR-068 — sufficient for human adjudication, deliberately short of an execution plan. | §2 picture; §4 step 0.3a; §10 |
| 3 | Record B-5 as **HF-001**, a pre-experiment harness field finding that survives independently of the A/B results. | `90-status/HARNESS-FIELD-FINDINGS.md`; §1 B-5; §10 |
| 4 | Constrain GitNexus at Phase 3 to frozen-baseline dependency evidence; candidate reconciliation must inspect each actual worktree. | §6.3 GitNexus row; §8 step 3 |

Ratifier's reading recorded with the approval: the design "tests the lanes on execution, not on whether they trip over information the harness has already discovered, while genuinely unknown implementation reality remains available as a discriminating signal." Decisions D-1 (FIB ratification), D-2, D-3, D-4, D-5, D-7, D-8, D-9 remain open; D-6 is decided.
