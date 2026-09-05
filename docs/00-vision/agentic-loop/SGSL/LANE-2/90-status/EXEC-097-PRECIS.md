# EXEC-097 — Milestone Precis

**Lane 2 Coordination Plane — the `e3` exemplar: a small, durable, governed path from `semantic_mediation(e3)` to bounded execution intent, and back**
Closed 2026-09-05 · branch `feat/org-graph` · design commit `a4e936c9` → closure `c2243c06` (+ follow-up `5489c11e`) · 17 commits · 30 files, 11,447 insertions under `tools/organism-graph/`, **0 lines changed under `sgsl/`**
WS_EFFICACY signed **GRANTED** by the human scope authority: exemplar ACCEPTED against the frozen oracle, 14/14 checks, oracle not narrowed, arc disposition **STOP HERE**.

---

## What it was

Three arcs had proven governance *facts*: the base arc's Steward ruling (2026-07-09), the EXEC-094 governance ruling (2026-08-13), and SGSL Lane 1's three typed operations plus EXEC-096's `semantic_mediation()` envelope (2026-09-02). Every one of them was a **read** — a verdict or a briefing produced in one call and handed to whoever asked. None of them could *carry* a case across time: suspend it for a human, survive a process death, join independent investigations without flattening their disagreements, hand bounded intent to a build pipeline, or notice afterwards that the governance it reasoned from had moved.

The SGSL FIB's own §13 gated that capability as **Lane 2**. It was opened on 2026-09-02 by a ratified directive (`FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE`) for exactly one bounded exemplar, and the hypothesis to falsify was written down and **frozen before the PRD** so the build could not design its own success test:

> Can `semantic_mediation(e3)` produce a small, durable, governed coordination path to bounded execution intent — and can successful execution return without being mistaken for governed resolution?

Half 1 fails by **bigness** (a routing system, a policy DSL, a state container that merely re-derives what the static ruling already said). Half 2 fails the moment any case **closes on a successful execution result alone**. Both had to be checked by a run, not asserted in a document.

## What shipped

|                          |                                                                                                                       |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| **Workstreams / gates**  | 16: WS0_BASELINE, WS11, GATE_L2_H1, GATE_R6, WS1–WS10, WS12, WS_EFFICACY — 13 execution phases, 3 human gates (L2-H1, R6, EFFICACY) |
| **New package**          | `tools/organism-graph/lane2/` — 12 modules + `__init__`, **4,425 LOC**, placed as a sibling of `sgsl/`, never inside it |
| **Contract**             | `contract.py` (759) — `CaseState` (17 fields, sealed after construction), `ImmutableProjection` (typed, deep-immutable view of the Lane 1 envelope), `RouteAuthorization = HumanGateGranted` (exactly one constructor), `ExecutionIntent` / `ExecutionResult` / `InvalidationMark`, 7 case statuses, `EXEMPLAR_SEAM_ID = "e3"` + `assert_exemplar_scope()` |
| **Write authority**      | `write_authority.py` (496) — the 22 PRD-096 Appendix C field-authority assignments as a table the package refuses to import without; every write routes through it |
| **Semantic boundary**    | `semantic_boundary.py` (225) — the **one** `semantic_mediation()` call site in all of Lane 2; captures the boundary referent (DEC-097-2) |
| **Coordination**         | `eligibility.py` (288), `join.py` (350), `convergence.py` (356), `reopening.py` (323), `resume.py` (160), `post_build_proof.py` (386), `build_adapter.py` (229) |
| **Human gate + surface** | `human_gate.py` (724) on the pinned runtime; `cli.py` (113) — exactly three commands: `list-pending-gates`, `grant-gate`, `deny-gate` |
| **Runtime**              | `langgraph==1.2.11` + `langgraph-checkpoint-sqlite==3.1.1` — the approved delta is **exactly two lines**; embedded MIT OSS library only, Platform/Server and LangSmith unauthorized (ADR-067-B §2.3) |
| **Tests + verifiers**    | 11 `test_lane2_*.py` script-runner modules + `verify_lane2_script_tests.py` (O-2 guard) + `verify_lane2_runtime_pin.py` + `verify_requirements_delta.py` — **6,973 LOC**; the oracle proof harness alone is 1,179 |
| **Decisions recorded**   | DEC-097-1 … DEC-097-13; ADR-067 (A–D) with amendments; GATE_R6 determination; three Phase-10 human rulings R10-1..R10-3; 5 pin-verified runtime findings |
| **Standing gates**       | O-2 guard 0 · script-test 11/11 modules exit 0 · requirements-delta 0 · runtime-pin 0 · containment-comparison 0 · sgsl-regression ×5 under **system** `python3` 0 · EXEC-097 validator PASS |
| **Proof**                | `LANE-2-E3-ORACLE-PROOF-RUN.md` — 14/14 oracle checks (12 PASS, 2 PASS-WITH-FINDINGS), the 3 non-discretionary checks PASS, AC-20 PASS; re-derivable from the persisted store with `--checks-only`; reproducible from scratch |
| **Terminal review**      | `LANE-2-E3-EFFICACY-REVIEW.md` — every claim re-derived at the gate; signed GRANTED 2026-09-05 |

## The capability gained

**Before:** the agentic harness could *ask* about governance. `semantic_mediation("stabilize loyalty accrual")` returned one validated envelope, and that was the end of the interaction: whoever received it had to hold it in a transcript, decide what to do, and start over if the process died or the graph changed.

**After:** the harness can **open a governed case on `e3`, carry it across processes and across a human's absence, and close it only when governance says so.**

```text
open(e3) ─ intake via the ONE boundary ─► fan-out (site_observer × 2 sites, evidence_locator) ─► join (contradiction KEPT)
   ─► eligibility (named predicate or named block) ─► interrupt()  … process may die here …
   ─► `python -m lane2.cli list-pending-gates`  → basis, findings, marks, required authority
   ─► `grant-gate --granted-by <human> --route <member of permitted set>`  (bound to case_id + checkpoint id)
   ─► resume precondition: re-run semantic_mediation, compare, invalidate, THEN progress
   ─► converge (obligations, not results) ─► ExecutionIntent through a replaceable adapter ─► /build consumes
   ─► ExecutionResult recorded  → status awaiting_post_build_proof   (success is NOT closure)
   ─► post-build proof on the CURRENT basis → conformant → closed
                                            → failed    → reopen ONLY the affected path; prior path stays readable by id
```

Concretely, eight things the harness did not have on 2026-09-02:

1. **A durable case identity that outlives the process.** One `case_id` == one checkpoint thread in a sqlite file outside the PT-2 application database. In the proof run the process that suspended each case was **SIGKILLed** before its gate was granted; a new process read the case back with all nine findings and the contradiction, and answered *what governed basis was this reasoning based on?* (oracle P1, P12). Nothing is reconstructed from a transcript.

2. **Human suspension as a store fact, not a chat turn.** `interrupt()` on the pinned runtime; the pending gate is readable by `list-pending-gates` from any process; the grant is bound to the exact checkpoint the human was shown and carries `granted_by` as an **explicit** operator argument — never `$USER`, `getlogin()`, `getpass` or a git identity (DEC-097-10; the package imports none of `os`, `getpass`, `pwd`, `subprocess`). HG-1…HG-4 were ratified individually as human-only fields *before* implementation (Gate L2-H1).

3. **A stale human decision that structurally cannot authorize, yet remains evidence.** After the basis moved (graph 0.1.0 → 0.2.0), grant #1 became `superseded: true`; `HumanGateGranted` could not be constructed from it; the case re-presented the gate with the invalidation marks in view; grant #2 was taken on the new basis. Both decisions are readable on the closed case (AC-7, P8, P12). SEC threat C2 (replay of a stale grant) is closed by shape, not by policy.

4. **Fan-out and join that preserve disagreement.** Findings are keyed by `(capability_id, finding_id)` with per-branch producer identity `site_observer@<site>`; the join is a union; the contradiction between `rpc_close_rating_slip` and `mint_points_rpc` survives as an explicit `ContradictionMark` that **blocks convergence until a current grant adjudicates it** (P3, DEC WS5). No narrative synthesis, no dropped branch.

5. **Selective, non-destructive reopening.** A failed post-build proof names *what* it invalidated (a claim, an evidence dependency, or a remediation assumption); a pure function maps that onto marks over dependent state; only the affected path reactivates — in case B, **seven of nine findings kept their original derivation** byte-for-byte while two named claims stayed on the record as what was claimed. Reopening **re-invokes no capability** (DEC-097-6; `reopening.py` imports neither `join` nor `semantic_boundary`). The two reopened shapes with no superseded grant are **refused by name** rather than built (R10-2, case C: nothing persisted).

6. **Governance freshness on every governance-dependent act.** Resume, gate and proof each re-run `semantic_mediation` through the single boundary, compare against the persisted projection, and invalidate before progressing (ADR-067-D §4.5). The persisted envelope is continuity, never new authority (P5, P8). The moved basis in the proof was a **real Lane 1 call over a real alternate sidecar** — no Lane 1 or Lane 2 function was patched.

7. **Execution success that is not resolution — proven by running the negative case.** `converge()`'s signature is `(CaseState, tuple[Obligation, ...]) -> Convergence`; it cannot accept an `ExecutionResult` by type (AC-10). Recording a `success` result moves the case to `awaiting_post_build_proof`; `closed` appears exactly once in the lineage, after a conformant proof (P11b). A failed pipeline under a still-current grant leaves the case `reopened` for a human.

8. **A replaceable seam to the build pipeline.** `ExecutionIntent` is a bounded handoff document (`intent_ref, case_id, basis_ref, route_authorization, scope=e3, obligations_at_convergence`) written to `lane2/.handoff/`; the real `/build` session consumed three of them and wrote three results; cycle 2 of case A ran on a *different* adapter defined outside `lane2/` with zero coordination change (P9).

**And the thing it cannot do, by construction.** `CaseState` has no field capable of holding a Lane-2-selected governance route — not a nullable one, not a validated-empty one (P6, read from the type). `RouteAuthorization` has one constructor and it takes a human's decision. The projected SGSL subtree is deep-immutable with full typed structure visible and every write path closed (DEC-097-1). Lane 2 **coordinates**; it still cannot **decide**. That is the ADR-066 boundary carried up one layer, and the smallness half of the hypothesis: 125 defined constructs (124 after the F-2 follow-up), 112 entered by the traced e3 walk, no registry, no rule engine, no router, no policy DSL, and the one named deferred shape (`DeterministicSingleton`) never built.

**Scope of the claim.** One seam, `e3`; one exemplar walk, thrice (cases A, B, C); one embedded runtime at one exact pin. Not claimed: a coordination framework, a second seam, cross-case scheduling, distributed coordinators, concurrency safety, any Lane 3 responsibility, or that the four probe-only runtime behaviours are documented facts.

## Milestone outline — what each phase proved

| Phase | Workstream | What it settled |
|---|---|---|
| 0 | WS0_BASELINE | Two pre-images persisted: exact hashes of the immutable set (`sgsl/*.py` + ratified schema) and a verbatim `requirements.txt` for the controlled-delta set. Containment became **diffable**, not asserted. |
| 1 | WS11 · **GATE_L2_H1** (human) | Runtime pinned (`langgraph 1.2.11` / `checkpoint-sqlite 3.1.1` / Python 3.14.6) and its evidence packet re-verified against the pin. HG-1…HG-4 ratified **individually** against ADR-067-A §1.3 — leaves, not the mixed-authority container. |
| 2 | **GATE_R6** (human, blocking) | E3-R6 (fork/replay mechanics) found **not load-bearing**; ADR-067-B §2.8 fired; comparative re-examination → **selection survives on a narrowed rationale** (R3/R4/R5 + narrowness). Standing consequence: any later claim the runtime was chosen for fork/replay is superseded. |
| 3 | WS1 | Contract module. `CaseState` sealed; typed immutability that preserves structure (DEC-097-1 — the opaque-mapping shortcut was rejected as gaming P6 by erasing type detail); one `RouteAuthorization` constructor. |
| 4 | WS2 · WS3 | The one semantic boundary + the write-authority table. Boundary captures what Lane 1 *returned* as the fidelity referent — without it P5 would have checked the projection against itself (DEC-097-2). The package refuses to import if the table drifts from the type. |
| 5 | WS4 · WS5 | Deterministic eligibility with a named unsatisfied predicate; fan-out/join keyed `(capability_id, finding_id)`; per-branch producer identity; the contradiction rule. 17/17 mutations after fixing two **test** blind spots a green run had hidden. |
| 6 | WS6 | Suspend/resume + CLI pair. Empirically confirmed the runtime restarts an interrupted node from its beginning → **binding order**: interrupt → resume value → validate currency → atomic append (DEC-097-11). An append before `interrupt()` duplicates human-authority records. |
| 7 | WS7 | Resume precondition. Probed for the *smallest* mechanism: the obvious one (`update_state`) was semantically wrong at that point — it drops the pending interrupt and can vanish a grant (FINDING 3); a fresh-input invoke re-presents the gate with zero new constructs. 19/19 mutations. |
| 8 | WS8 | Convergence over obligations (never results) + the replaceable adapter (a handoff document to the existing `/build`). The same rejected construct, `update_state`, became the one lawful persistence path **once the thread is at END** (FINDING 4) — re-probed under the new precondition instead of inheriting the verdict. context7 made a **hard requirement** for every runtime sentence. 24/24 mutations after three test blind spots. |
| 9 | WS9 | Post-build proof + invalidation mapping. `governed_resolution()`; three named invalidation kinds with e3 detectors; a pure dependency walk; the proof marks the contradiction, never the grant. |
| 10 | WS10 | Selective non-destructive reopening. Supersession is **read** (four monotonic currency lookups), only affected derived state re-derived, the walkable path is the human gate on a moved basis, FINDING 5 (gate re-presented at END after `update_state`). Human rulings **R10-1..R10-3** fixed the authoritative reading for the proof. 24/24 mutations. |
| 11 | WS12 | Oracle proof run. Parent = pure reader; every act in a child interpreter; SIGKILL before grant; CLI as a real subprocess; moved basis = real Lane 1 over a real alternate sidecar; `/build` as the P9 consumer. **14/14**, non-discretionary 3/3. 9 injected defects, 1 survived first contact (aliased second `semantic_mediation` importer) and the check was hardened before publication. |
| 12 | **WS_EFFICACY** (human) | Every claim re-derived at the gate: 12 gates exit 0, `--checks-only` 15/15, a fresh independent walk 15/15, oracle proven unnarrowed by git (one commit, zero diff since freeze). F-1 (R10-1 reading of P10) ACCEPTED; F-2 (dead accessor) → deleted in `5489c11e`. **GRANTED.** |

## Governance decisions that now stand

- **The one-call-site invariant (AC-2 / DEC-097-7).** `semantic_mediation` has exactly one caller across Lane 2 — intake, resume and post-build all route through `semantic_boundary.py`. A second caller falsifies AC-2 (stricter than oracle P4) and the proof harness resolves import aliases to catch it. This is the assembler directive §9 boundary — *no accidental second SGSL* — made mechanical.
- **Authority follows provenance, not the writer (Gate L2-H1).** `human_gate_decisions[]` is the only mixed-authority aggregate; its leaves are classified individually; the gate-recording capability is the *atomic assembler*, not the *author*, of the human values. `granted_by` is attribution, not non-repudiation (PRD §C.7) — and never derived from a principal (DEC-097-10), because that would silently invalidate the HG-2 ratification.
- **Freshness is the answer to tamper-evidence, for v0 (ADR-067-D §4.5).** The envelope carries version strings, no digests. Rather than amend the Lane 1 contract, every resumed case re-runs `semantic_mediation` and compares. A digest remains a legitimate future re-ratification, not an EXEC fix.
- **The persisted envelope is continuity, never authority (oracle P8, amended before freeze).** Reading state after restart is the point of durability; using it as *new semantic authority* is the prohibition.
- **Reopening never re-invokes capabilities (DEC-097-6) and refuses by name what e3 does not reactivate (R10-2).** The only reactivated path is the human gate on a moved basis.
- **Runtime claims must be sourced in-phase (ADR-067-B §2.3, user-ratified 2026-09-04).** A sentence about what LangGraph does either cites an OSS-surface page fetched via context7 in the same phase or says *probe-only*. A claim from memory is inadmissible even when true. Four behaviours the build depends on are **probe-only** and every pin bump must re-probe them.
- **Script-runner rule is a gate invariant (DEC-097-9, DEC-097-13 / O-2).** Every `test_lane2_*.py` returns a failure list and `sys.exit()`s; `verify_lane2_script_tests.py` enforces it by AST before any test runs. `python3 test_lane2_*.py` is a **double false green** (glob runs one module; system python has no langgraph) and is named as such in every gate.
- **No new runtime dependency, ever (O-1).** Click/Typer and Hypothesis each add a line that fails `requirements-delta`. stdlib `argparse`; hand-rolled property cases.

## The defects the build caught in itself

The method was constant across ten phases: **make every new gate fail on purpose before trusting it green**, and mutation-test each workstream's checks against injected defects. Totals: WS1 5/5 · WS4/5 17/17 · WS7 19/19 · WS8 24/24 · WS10 24/24 · WS12 9/9 after one hardening. What that surfaced was not mostly code defects — it was **test blind spots**: a determinism check over a state where every predicate was trivially constant; an exception check satisfied by the wrong subclass; a negative case that never built the state it claimed; a coincidentally order-preserving sort; a code limb that could never fail by name; and, in the proof harness itself, a call-site count that matched the bare name only, so an aliased import of `semantic_mediation` walked straight through the check that guards the AC-2 boundary. Each was fixed in the **test** (or, once, by reshaping a limb into a loud refusal), never by weakening the check.

Two lessons the checkpoint recorded for the remaining gates, worth carrying out of the arc: *across three audit rounds, three of four defects were introduced by the fix to the previous one*; and *a structural claim about a document must come from parsing it* — a duplicate-key report was a concatenation artifact and had to be retracted; the checkpoint file itself was two concatenated JSON documents for a phase and `jq` printed both without complaint.

## Where it stops

**Hard, at the gate it entered through.** The Lane 2 subsection of `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 authorized one bounded exemplar and this build consumed it. `assert_exemplar_scope()` refuses any edge but `e3` at runtime; widening means opening a gate, never editing the guard. A second seam, a reusable coordination framework, cross-case scheduling, distributed coordinators, adopting a LangGraph-style orchestration *platform* (as distinct from the embedded library), or any Lane 3 responsibility inside Lane 2 needs a successor FIB or an amendment. **Lane 3's subsection remains closed.**

**Carried, not fixed.** The moved basis was a loader-path injection, not a naturally evolved graph. Concurrency was not exercised. The evidence-vanished-on-unchanged-basis shape was not staged (`evidence_ref` is the one address form with no path). The `git hash-object` glob in the containment gate is locale-dependent. `D-R8` in the FIB is still a dangling label. The persisted proof stores are git-ignored and live on one machine; the walk is reproducible, which is the durable form. `feat/org-graph` is unmerged to `main`.

---

`★ Insight ─────────────────────────────────────`
**The oracle did more work than the tests.** Every Lane 2 test passed at every phase, and that was never the evidence — oracle rule 2 forbade it. The proof run read the persisted sqlite by checkpoint id, the shipped source by AST, the `CaseState` type through `dataclasses.fields`, the steward ruling YAML and the sidecar directly, and compared. WS10 is the sharpest case: a "recompute everything derived" reopening passes every Lane 2 test and falsifies P2. A build that had been allowed to write its own success test after seeing its implementation would have written one that recomputation passes.

**Smallness is a number, and it moved.** P11a-ii is a diff between what the package defines and what the e3 walk entered. The terminal review's one follow-up deleted a two-line accessor; the count went 125 → 124 defined, 13 → 12 unexercised, and every gate stayed green. The predicate that guards against "a large generic routing system" turned out to be sensitive to two lines — which is what you want from the check that decides whether Half 1 of the hypothesis held.

**A rejected construct can be the right one under a different precondition.** `update_state` was rejected in Phase 7 (it drops the pending interrupt and can vanish a grant) and adopted in Phase 8 as the one lawful persistence path — because the thread was now at END and the precondition had changed. The verdict was re-probed, not inherited. That is the same discipline as re-deriving the oracle at the terminal gate instead of trusting the report under review.
`─────────────────────────────────────────────────`
