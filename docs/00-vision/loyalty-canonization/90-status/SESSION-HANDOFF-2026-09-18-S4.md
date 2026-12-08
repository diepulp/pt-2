# Session Handoff — Loyalty Accrual Architecture Discovery (session 4 start)

**Written:** 2026-09-18, end of coordinator session 3, on `feat/org-graph` (worktree `trees/feat/org-graph`). **All work is committed** (see §6).
**Supersedes:** `SESSION-HANDOFF-2026-09-18-S3.md`, which is kept for provenance.
**Read next:** `LEDGER.md` resume brief → `PHASE-6-RULINGS.md` → `docs/02-design/RFC-LOYALTY-ACCRUAL-POLICY-ITEMS.md` → terminal §13.

## 0. SUPERSEDING NOTICE: Phase 6 is on INTEGRITY HOLD (2026-09-18)

- **Directive:** `fail-hold-disposition-phase-6.md`.
- **Do not** put the audit §6 decisions or the second H-4 ruling to the human, and do not draft H-5.
- **This arc now supplies evidence only.** The fixture is `docs/00-vision/agentic-loop/SGSL/30-reference/LOYALTY-PHASE6-INTEGRITY-FIXTURE/` (a frozen oracle; the harness under test must not read it).
- **Active work** moves to the harness tooling arc (`docs/00-vision/agentic-loop/SGSL/20-plans-briefs/`: provisional direction + Amendment 01). Its FIB still waits on 4 human decisions (Amendment 01 §5).
- **Resume Phase 6** only when the upgraded harness hits the fixture's must-hit set (manifest §4).
- §2–§5 below describe the state that is *held*. §4's work list is suspended.

## 1. Where the arc stands

| Phase | State |
|---|---|
| 0–5 | DONE (terminal `00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md`, Candidate A) |
| **6** | **IN PROGRESS.** H-6, H-3, H-2, H-1 RULED. **H-4 PARTIAL** (item 4 + lifecycle containment frozen). H-4 remainder, then H-5, pending |

## 2. Rulings this session (full text in `PHASE-6-RULINGS.md`)

- **H-2 = Candidate A.**
  - PM (RatingSlipService) owns settled theo for every rating-slip record, whether its visit is rated or ADR-014 unrated.
  - LA alone decides eligibility, and never evaluates theo from raw inputs or from the frozen record.
  - Measurement corrections are PM-owned; whether they exist, and their form, is H-4.9.
  - H-5 must reconcile ADR-019 Path 1 and D2.
  - RFC: `RFC-LOYALTY-ACCRUAL-THEO-OWNER.md`.
- **H-1: SRL owners bound to SRM services.**
  - Terms:
    - `settled_theo` is a `telemetry_fact` with `authority_posture: estimated`.
    - `accrual_disposition` has `may_be_authored_by: none` and is never persisted.
    - Positive terms only (SRL Rule 7). "Rated play" stays VisitService/ADR-014's.
  - Records: two, SRL-RS-001 and SRL-LOY-001, **authored only after H-4 and H-5**.
  - `accrued_points`:
    - it means `base_accrual` rows only, and its sole author is LA's accrual boundary;
    - **two live second-author paths** are registered as gaps that block PRD entry: the mid-session RPC's caller-chosen reason, and direct inserts allowed by the `loyalty_ledger_insert` RLS policy;
    - defect note: `docs/issues/loyalty-ledger/ISSUE-LOYALTY-LEDGER-BASE-ACCRUAL-SECOND-AUTHOR.md` (OPEN, unrated, static reading).
  - RFC: `RFC-LOYALTY-ACCRUAL-SEMANTIC-OWNERS.md`.
- **H-4 item 4: CONTAINED.** Settlement states:
  - `settled`: sufficient inputs, on any path;
  - `abandoned`: insufficient inputs on an **upstream-forced** settlement;
  - `not_computable`: insufficient inputs on an **operator** settlement;
  - `settle_path` is the cause only.
- **Lifecycle containment (standing; migration boundary "must not change"; binds H-5).**
  - Loyalty canonization may not change VisitService or PlayerService rules on slip termination, rollover, status, exclusion or `end_time`.
  - The only reach across the boundary is the H-3 seam.

## 3. Working method (unchanged; use it for every remaining gate)

1. The coordinator drafts an RFC in `docs/02-design/` (RFC-001 layout; status "Draft — for human review"; §7 left open).
2. The human writes `90-status/H-n-ratification-provisional.md`. They may rewrite it in rounds; re-read it each time.
3. The coordinator writes `90-status/H-n-ratification-review.md`, substantiating or refuting **each** correction against the repo and proposing minimal amendments.
4. The human freezes via AskUserQuestion. A partial freeze is allowed (H-4 precedent).
5. The coordinator records it in: `PHASE-6-RULINGS.md`; terminal §13 (≤ 200 lines; `check_anchors.py --strict`); `MIGRATION-BOUNDARY.md` (≤ 60 lines; now 57, **near cap**); RFC status and §7; the ledger; memory.

**Standing checks, applied during design, not only after:**
- **plpgsql_check** (S3 handoff §3a recipe) plus a **body search**. The dependency graph can't see copy-paste duplication or read-vs-write (LH-12).
- **Containment test** (H-4 RFC §3.1): an answer must be satisfiable using only PM settlement, LA's accrual boundary, and data the upstream paths already hand over. Otherwise contain it and defer.
- **Scope and semantic triggers** (audit §4): watch for
  - a fix stated in another context's data;
  - "one X for all writers or consumers";
  - reassigning meaning stored in another context's table;
  - a word another canon governs (settled, projection, eligibility, complete);
  - relative words used as definitions (upstream, operator);
  - counts that merge categories.
- **When recording a ruling,** any "carried to H-n" clause must also change H-n's question text (lesson from the H-1 vocabulary gap).

## 4. Remaining work

- **FIRST: the integrity audit decisions.** Read `SEMANTIC-AND-SCOPE-INTEGRITY-AUDIT.md` §6 and put its 6 decisions to the human before any further ruling:
  - SA-1: rename `settle*`?
  - SA-2: re-word H-4.4's discriminator?
  - SC-6: adopt a downstream containment rule?
  - SC-2/SC-3: limit the sideways reach?
  - SC-1: bind H-5 to leave game-parameter meaning with CasinoService?
  - SA-3/SA-4: reclassify `balance_projection`, and say eligibility "applies"?

  SA-1 and SA-2 affect frozen wording (H-1 term naming, H-4.4). Decide them before the SRL records or H-5.

- **H-4, second provisional ruling.** See the RFC `RFC-LOYALTY-ACCRUAL-POLICY-ITEMS.md` §4 and §7.
  - Constrained proposals awaiting ratification:
    - 1 `floor` rounding;
    - 2 no evaluation-time defaults (missing key → `not_computable`);
    - 3 integer cents (**accept the ±1-point boundary effect of H-2**);
    - 5 retire the multiplier;
    - 6 pause-excluded;
    - 8 keep history as stored, labelled `historical_theo`;
    - 9 LA `adjustment`/`reversal` only;
    - 10 retire the mid-session reward.
  - **Business decisions, no recommendation:**
    - 7 bet of record: (a) operator final, else last live (today); (b) always last live; (c) final required;
    - 11 retro horizon: (a) none (today); (b) a supervised make-good via adjustments; (c) a retro `base_accrual` run.
- **H-5.** The ADR reconciliation:
  - ADR-019 Path 1 and D2 (bound by H-2);
  - D1 `round` → `floor` (if item 1 is ratified);
  - D2 defaults and multiplier removal (items 2 and 5);
  - P7 / SRM `:479` (item 10);
  - ADR-039 D1 §5 re-read or amend.

  Draft it after H-4 closes. It must apply the containment test.
- **After Phase 6:** successor acts only (FIB §17): SRL records, SRM corrections, lint rules, the Wave-1 row 47 amendment, and a Visit/Exclusion lifecycle arc for the deferred findings.

## 5. Traps and lessons from this session

- **Drift across service boundaries.** The coordinator proposed repairing Visit data ("last activity" end bound). The user stopped it; the containment rule is the result. See memory `feedback_contain-remediation-blast-radius.md`.
- **"Ledger row" ≠ "accrued points".** The H-1 RFC's writer table conflated them. The human caught it, and the review then found the second-author paths. Classify writers by the **meaning** they author, not the table.
- **Defining a state by one attribute can merge it with another.** Separating `settle_path` from state made `abandoned` identical to `not_computable` until a second attribute (who ended play) told them apart.
- **Qualifiers can loosen a frozen ruling.** "No *authoritative* persisted representation" would have allowed a cache; H-3 says "derived, not stored".
- **The local DB** has every worktree migration plus 19 print-connector migrations from 2026-07-07 (disjoint from accrual). Local data is 13 seed slips, all `loyalty_points_v1`, and 0 `compliance_only` slips. Evidence is code paths, not observed data.
- Still true: verify memory-cited paths; read an ADR section to its end; use `git -C` / absolute paths; bound all output.

## 6. Commits this session

- `4417926e` H-2 ruled
- `e9ee66b7` H-1 ruled + defect note
- the session-close commit (H-4 RFC, partial H-4 ruling, this handoff)
- Untracked and not ours: `docs/00-vision/agentic-loop/SGSL/20-plans-briefs/` (leave it).
