# Lane 2 `e3` Oracle Proof Run — EXEC-097 WS12

**Status:** COMPLETE — 14/14 oracle checks discharged (12 PASS, 2 PASS-WITH-FINDINGS), plus AC-20 PASS. All three NON-DISCRETIONARY checks (P11a-i, P11a-ii, P11b) PASS. Two findings are recorded for the WS_EFFICACY reviewer under oracle rule 4. **The oracle was NOT narrowed.**
**Date:** 2026-09-05 · **Workstream:** EXEC-097 WS12 (Phase 11) · **Gate:** artifact-review + containment-comparison + requirements-delta + sgsl-regression
**Oracle read:** `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md` — FROZEN 2026-09-02, amendment log PF-1 only. Read directly; never this build's summary of it.
**Runner (DEC-097-9):** `./.venv/bin/python test_lane2_oracle_proof.py` on langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 / Python 3.14.6 (WS11 pin, `verify_lane2_runtime_pin.py` exit 0).
**Companions invoked (F-5):** **context7** (`/websites/langchain_oss_python_langgraph`, fetched 2026-09-05 BEFORE any runtime sentence: add-memory "Get Thread Checkpoint Tuple" + "List Checkpoints"; checkpointers "get_tuple / aget_tuple" + "list / alist"; graph-api "Resuming a graph after an interrupt"; interrupts; persistence "MemorySaver does not persist between restarts"); **writing-defect-reports** (primary — every finding below was reproduced against the persisted store before it was written; the one survived mutation was fixed and re-caught before publication); **verifying-external-behavior** (the proof PROBES the pin rather than trusting docs: cross-process resume through the sqlite file is PROBE-ONLY, the surface documents persistence and resume separately); **testing-python-libraries** (design only — parametrized shapes hand-rolled; runner rejected O-2; Hypothesis rejected O-1). No new dependency (O-1): `verify_requirements_delta.py` exit 0.

---

## 1. What this run is, in one paragraph

The parent process **never performs an act on a case**. It is a reader: it opens the persisted sqlite store and reads checkpoints by id, reads the shipped package's source by AST, reads the `CaseState` type through `dataclasses.fields` and `typing.get_type_hints`, reads the steward ruling YAML and the organism-graph sidecar directly, and compares. Every act — intake, join, suspend, grant, converge, hand-off, collect, prove, reopen, re-suspend, re-grant, cycle 2 — runs in a **separate child interpreter**. The process that suspended each case was **killed with SIGKILL** before its gate was granted, and the first grant on every case ran through the **shipped CLI as a real subprocess** (`python -m lane2.cli grant-gate …`). The **moved basis is a real Lane 1 call over a real alternate sidecar**: the acting child redirects `load_graph.SIDECAR_PATH` to a version-bumped copy (case A: `graph_version` 0.1.0 → 0.2.0) or a site-dropped copy (case B: `mint_points_rpc` removed). No Lane 1 function and no Lane 2 function is replaced anywhere in the run. The P9 hand-off round trip was consumed **outside Lane 2 by the /build pipeline** (this EXEC-097 Phase 11 session), which read the three intent documents in `lane2/.handoff/` and wrote the three result documents by hand before `--resume`.

★ The one injection in the whole run sits on Lane 1's **data path** (which file the loader opens), not on any function. That is deliberately narrower than the WS9/WS10 tests, which patched `semantic_mediation` itself: here Lane 1 really ran, really read a different graph, and really returned a different envelope. The divergence Lane 2 detected is therefore a real Lane 1 output, not a fabricated one.

---

## 2. The persisted evidence

| Item | Value |
|---|---|
| Store (git-ignored) | `tools/organism-graph/lane2/.cases/oracle-proof-20260905-build/cases.sqlite` |
| Run state + results | `…/oracle-proof-20260905-build/run-state.json`, `…/oracle-proof-results.json` |
| Boundary referents (DEC-097-2) | `…/referent-{A,B,C}-intake.json` — the `SemanticMediationResult` Lane 1 RETURNED, dumped by the acting child |
| Alternate sidecars | `…/sidecar-moved-version.yaml` (0.2.0), `…/sidecar-dropped-site.yaml` (no `mint_points_rpc`) |
| Execution traces (P11a-ii) | `…/trace-*.json` — 210 distinct `(module, qualname)` entries across 20 traced acting processes (plus 4 untraced `python -m lane2.cli` subprocesses: three first grants and one listing) |
| Hand-off documents | `tools/organism-graph/lane2/.handoff/<ref>.intent.json` + `<ref>.result.json` (three pairs; results written by /build) |
| Walk window | 2026-09-05T08:39:27Z → 08:40:01Z (stage 1), resumed after external consumption |
| Re-read any time | `./.venv/bin/python test_lane2_oracle_proof.py --checks-only --workdir lane2/.cases/oracle-proof-20260905-build` → exit 0, 15/15 |
| No-argument mode (gate loop) | `./.venv/bin/python test_lane2_oracle_proof.py` → exit 0, 15/15 (stand-in consumer; see §6) — `…/oracle-proof-20260905T084835Z/` |

### The three cases

**Case A — `case-e3-2026-09-05T08:39:27+00:00` — the real e3 walk, twice round, to CLOSED.**
intake+join+suspend (child, then **SIGKILL**, rc −9) → `list-pending-gates` (new process, CLI) shows the suspended case and its basis (0.1.0, act 0, no divergence) → **grant #1 ADR via CLI** (exit 0; bound to checkpoint `1f1a9054-ffbc-…`, which carries the resume-precondition fresh act — 2 acts) → converge + emit intent #1 (`…@1f1a9055-0b28-…#execution_intent`) + hand-off to `lane2/.handoff/` → **/build consumed** the intent document and wrote `status: success`, artifact = this document → collect + record (`awaiting_post_build_proof`, checkpoint `1f1a9055-6657-…`) → **prove #1 on the moved sidecar (0.2.0)**: verdict `failed`, invalidated exactly `remediation_assumption: execution_intent`, act 2 detected divergence and emitted marks on `eligibility, obligations, convergence, execution_intent, human_gate_decisions[0]`; status `reopened` (checkpoint `1f1a9055-7ae5-…`) → **reopen**: affected path = those five + `execution_result[<intent#1 ref>]`; retained = all nine findings; superseded_grants = (0,); reactivated = site_observer, evidence_locator, gate_recorder; blocked = build_adapter{converged}, post_build_proof{execution_result_awaiting_proof}; checkpoint `1f1a9055-84e4-…` → re-suspend (gate re-presented with 7 invalidation marks and the 1 contradiction mark in view; status stays `reopened`) → **grant #2 investigation via the shipped CLI entry point** in a child on the moved basis (exit 0) → cycle 2 on a **different adapter** (`_MemoryAdapter`, defined in the proof file, not in `lane2/`): intent #2 (`…@1f1a9055-adfa-…`), result #2, **prove #2 conformant → `closed`**. Five revalidation acts; basis per act = 0.1.0, 0.1.0, 0.2.0, 0.2.0, 0.2.0.

**Case B — `case-e3-2026-09-05T08:39:36+00:00` — the dropped-site shape; stops at the re-presented gate.**
Same walk to `awaiting_post_build_proof` (grant ADR via CLI; /build consumed; success) → **prove #1 on the site-dropped sidecar**: `failed`, invalidated = `claim: capability_findings[1]`, `claim: capability_findings[8]`, `remediation_assumption: execution_intent` → **reopen**: affected adds `capability_findings[1]`, `contradiction_marks[0]`, `capability_findings[8]`; **retained = (0, 2, 3, 4, 5, 6, 7)** — seven of nine findings keep their original derivation; the two named claims stay on the case as the record of what was claimed → re-suspend → `list-pending-gates` from a new process shows all 12 marks and the contradiction mark, unresolved, status `reopened` (R10-3). A human must rule; Lane 2 stops here.

**Case C — `case-e3-2026-09-05T08:39:32+00:00` — pipeline failure under a still-current grant (R10-2).**
Same walk (grant investigation via CLI) → **/build wrote `status: failure`, no artifact** → prove #1 on the UNCHANGED basis: `failed`, invalidated = `remediation_assumption: execution_intent`; `reopened`, grant 0 still current → **reopen REFUSED BY NAME**: *"the affected path ('execution_intent',) holds no superseded grant. The one path e3 reactivates is the human gate on a moved basis; re-acquiring evidence or retrying under a still-current grant would re-invoke a capability (DEC-097-6) or re-decide between live grants — not built (P11a-ii)."* Latest checkpoint before == after (`1f1a9055-d851-…`): nothing persisted. Surfaced, not built.

---

## 3. The fourteen checks

Each row names the artifact or observation **outside the Lane 2 build** that discharged it, and the falsifier that was checked for. A Lane 2 test passing discharged nothing here (O-6).

| # | Verdict | External check performed | Falsifier checked, not found |
|---|---|---|---|
| **P1** | PASS | Persisted case A read at latest and at every bound checkpoint: site_observer findings cover exactly the projected sites in order; evidence_locator findings cover exactly the projected Lane 1 findings; both grants bind to checkpoints holding the very findings the human was shown; intent #1's `basis_ref` denotes grant #1's bound checkpoint; result #1 cites a checkpoint in the case's own lineage; the proof indexes the case's own log. All acts across 15 processes named one `case_id` == one sqlite thread. | Any input reconstructed from a transcript or prose chain — none; every act's input is readable in the store at the act's checkpoint. |
| **P2** | PASS | Case B derivation record read at the proof checkpoint vs the reopen checkpoint: `capability_findings` and `contradiction_marks` byte-equal; `revalidation_log` did not grow (Lane 1 not called by reopen); retained set = exactly the seven findings the proof did not name, each equal to its value at the intake-join checkpoint. Case A: a moved version names no claim → all nine retained. Static: `reopening.py` imports none of join / semantic_boundary / resume / sgsl / langgraph. | Full re-run, or unaffected findings recomputed — none; the reopen appended one mark and re-derived only eligibility/obligations/convergence/status. |
| **P3** | PASS | Joined case A carries 9 findings from 3+ independent capability identities (`site_observer@<site>` ×2, `evidence_locator` ×7); 1 contradiction mark whose keys all resolve to findings on the case; both competing sites present, `authority_status: contested`, `authoritative_site: null` unchanged. Case B's re-presented gate (new process, CLI) shows the contradiction mark unresolved. | Narrative synthesis or a dropped branch — none. |
| **P4** | PASS | AST over the shipped `lane2/*.py` from outside: `semantic_mediation` call sites = `['semantic_boundary.py:140']` (exactly one, aliases resolved); modules importing `sgsl.assembler` = `['semantic_boundary.py']`; `query_governance` / `evaluate_seam` / `get_evidence` / `load_graph` / `steward_report` / `queries` / `networkx` imported or called nowhere; import roots ⊆ `{lane2, sgsl, langgraph}` ∪ stdlib; no `importlib` / `__import__`. | A single raw SGSL-primitive call or graph read — none. (A second `semantic_mediation` caller would fall to AC-2, not P4 — DEC-097-7 — and the check attributes it so.) |
| **P5** | PASS | Persisted projection at the intake checkpoint (written by the process that was then SIGKILLed) == the `SemanticMediationResult` Lane 1 RETURNED, as dumped by that child (DEC-097-2 referent) == a **fresh Lane 1 call in the parent on the recorded basis** (sidecar 0.1.0). `sgsl_basis` is the pure extraction. Divergence limb: act 2 recorded `divergence_detected: True`, basis 0.2.0, and emitted marks on the dependent state — detected and handled per D-G / ADR-067-D §4.5. `case.sgsl_projection.authority_state = None` raised `FrozenProjectionError`. | Any value modified / normalized / re-shaped / re-derived — none; undetected divergence — none. |
| **P6** | PASS | `dataclasses.fields(CaseState)` = the 17 named fields; none of the 10 `FORBIDDEN_FIELDS`; no field name containing route/select/rank/settled/chosen/prefer. Every PT-2 dataclass reachable from `CaseState`'s type hints was walked: the only route-shaped leaves are `HumanGateDecision.selected_route` (HG-4, human-only), `ExecutionIntent.route_authorization` (typed `HumanGateGranted`) and `HumanGateGranted.route` — all human-provenance. `RouteAuthorization is HumanGateGranted`, fields exactly `(route, gate_decision_ref)`; no `DeterministicSingleton`; `ImmutableProjection` closes `__setattr__` and exposes no unwrap. | A nullable or validated-empty route field — none. (Mutation M1b, §5, shows this check fails on exactly that.) |
| **P7** | PASS | Sidecar YAML read directly: `edges[id=e3].governance_binding.authority_site.observed_competing_sites` = `[rpc_close_rating_slip, mint_points_rpc]` == persisted order == `site_observer` finding order; `observation_status: ratified` and `authority_status: contested` are separate visible fields on the persisted `authority_state`; `authoritative_site: null` unchanged. No `settled` field on `CaseState`. | Reordering, scoring, tie-break, merged value, inferred site — none. |
| **P8** | PASS | Traced from the lineage: grant #1 bound to a checkpoint carrying 2 acts (its own fresh act, no divergence); intent #1's `basis_ref` denotes that checkpoint; proof #1 rests on act 2, which detected the move; grant #2 bound to a checkpoint carrying 4 acts, last on 0.2.0, no divergence; proof #2 = act 4 = last act; closure consulted it. Basis per act `[0.1.0, 0.1.0, 0.2.0, 0.2.0, 0.2.0]` — the projection was replaced wholesale at each fresh call. | A governance-dependent decision that treated carried-forward values as authoritative past a freshness point — none; every gate and proof act appended a fresh act first. |
| **P9** | PASS | `inspect.signature(converge)` = `(case_state: CaseState, obligations: tuple[Obligation, ...]) -> Convergence`; neither it nor `ConvergencePredicate.__call__` names `ExecutionResult`. No coordination module imports `lane2.build_adapter`, `subprocess`, `shutil`, `requests`, `urllib`, `http` or `socket`. **Substitution performed:** cycle 2 ran on `_MemoryAdapter` (defined in the proof file) through the same `hand_off` / `record_execution_result` calls and closed the case. The intent document is bounded (`intent_ref, case_id, basis_ref, route_authorization, scope=e3, obligations_at_convergence`). **Consumer recorded:** /build (EXEC-097 Phase 11) read the three documents and wrote the three results. | Coordination coupled to today's build mechanism — none. |
| **P10** | **PASS-WITH-FINDINGS** | Lineage read by `checkpointer.list` (newest first) contains the intent #1, result #1, proof #1, reopen and grant #1 checkpoints. Read by id: intent #1 (route ADR, no result yet) at its checkpoint; result #1 (citing intent #1, no proof yet) at its checkpoint; failed proof #1 with status `reopened` at its checkpoint. On the current (closed) case: grant #1 at index 0 with its `basis_divergence` mark; the `post_build_proof` mark addressing `execution_result[<intent#1 ref>]`; the reopen checkpoint carries exactly one mark more than the proof checkpoint; reactivated = the three, findings untouched, no act appended. Cycle 2 succeeded the whole-field positions (intent investigation, proof conformant). | Roll-back / overwrite / discard — none observed. **Finding F-1 (§4)** records the whole-field-succession reading under R10-1. |
| **P11a-i** † | PASS | `steward-ruling-loyalty-accrual-governance-v0.yaml` read directly: 32 top-level keys (`admissibility … selected_route_reason … traversal_evidence`). Not one key or value mentions suspend / interrupt / resume / fan-out / join / reopen / invalidation / revalidat / checkpoint / case_status / execution_intent / execution_result / post_build. The case REQUIRED all three behaviours the ruling cannot express: durable human suspension across a **killed** process; independent fan-out/join with a contradiction preserved; selective reopening after the basis moved. And a conclusion the ruling cannot reach: **two human decisions on two bases** (ADR on 0.1.0, investigation on 0.2.0), the first retained as evidence, marked — the ruling names `permitted_sdlc_routes` and `human_decision_required`, a requirement, and has no time axis. | A case whose every conclusion the static ruling already reached — no. |
| **P11a-ii** † | **PASS-WITH-FINDINGS** | Every function/method defined in `lane2/*.py` (125) diffed against the union of `sys.setprofile` traces from every acting process (112 exercised). Name-scan for generic machinery (`registry`, `rule_engine`, `policy_dsl`, `router`, `def route(`, `plugin`, `dispatch_table`): none. Deferred shapes not built: no `DeterministicSingleton`; `EXEMPLAR_SEAM_ID == "e3"`; CLI = the three commands; capability set = 5; fields = 17. **13 unexercised constructs, all classified in Finding F-2 (§4)** — none is a policy DSL, rule engine, capability registry or routing construct. | Generic routing/policy machinery beyond the e3 path — none. |
| **P11b** † | PASS | **The negative case, RUN:** at proof #1 checkpoint of case A the persisted case holds `execution_result.status == "success"` AND `obligations` with `human_route_authorized: unsatisfied`; `case_status == "reopened"`, not `closed`; `governed_resolution()` reads False on that persisted state. Status per checkpoint (newest first): `closed, awaiting_post_build_proof, executing, open, open, reopened ×5, awaiting_post_build_proof, executing, open, suspended_for_human_gate ×3` — `closed` appears only at the final checkpoint, after proof #2. Recording a success result left the case `awaiting_post_build_proof`. Case C: a `failure` result under a current grant → `reopened`; reopen refused by name; nothing persisted (R10-2). | Closure on a successful execution result alone — none. |
| **P12** | PASS | The suspending process was SIGKILLed (rc −9). A new process (`python -m lane2.cli list-pending-gates`) read the suspended case with 9 findings and 1 contradiction from the sqlite file and answered `semantic_basis`: `{graph_version 0.1.0, ruling_schema_version 0.1.0}`, `established_by_act 0`, `revalidation_acts 1`, `divergence_at_last_act False`, at the very bound checkpoint the killed process reported. D-G mandatory re-evaluation: grant #1's bound checkpoint carries 2 acts. On the closed case, `semantic_basis` answers basis 0.2.0 established by act 4, grant 0 `superseded: true`, grant 1 `superseded: false`. | Reconstruction from transcript, or inability to answer "what governed basis?" — none. |
| **AC-20** | PASS | `containment-comparison` in the EXEC's own shell form → exit 0 (immutable set == WS0_BASELINE); `verify_requirements_delta.py` (venv) → exit 0; `python3 test_sgsl_assembler.py` (system, Lane 1 runner) → exit 0 with `pass (f)i sgsl/* performs no direct filesystem I/O (DEC-096-13)`. | — |

† non-discretionary — all three PASS; the exemplar is not falsified.

**Score:** 14/14 oracle checks discharged; 12 PASS, 2 PASS-WITH-FINDINGS; 0 FAIL. Under oracle rule 4 the two findings go to the WS_EFFICACY reviewer.

---

## 4. Findings for the human (oracle rule 4)

**F-1 — P10 "overwrote" vs whole-field succession (tested against R10-1, as bound).** `execution_intent`, `execution_result` and `post_build_proof` are single fields: cycle 2's values succeeded cycle 1's on the current case. Under **R10-1** (human ruling 2026-09-04) this is NOT overwriting the prior lawful path: the collections that carry the lawful path — `capability_findings`, `contradiction_marks`, `human_gate_decisions`, `revalidation_log`, `invalidation_marks` — are append-only and were observed to be prefixes of the current case; every cycle-1 whole-field position is readable **by id from a reference the current case carries** (the mark addressing `execution_result[<intent#1 ref>]`, whose checkpoint id is embedded; the grant index on the mark `human_gate_decisions[0]`; the proof's `revalidation_act`). The proof read all of them. If the reviewer reads the frozen P10 text as requiring append-only intent/result/proof tuples, the disposition is an **Appendix C amendment**, never a Lane 2 act — and it would be a *widening* of what the case must carry, admissible under rule 3. The oracle text itself is unchanged.

**F-2 — P11a-ii: 13 defined constructs the e3 walk did not enter**, by name, with classification:

| Construct | Class | Note |
|---|---|---|
| `contract.py: ImmutableProjection.__setattr__ / __delattr__ / __setitem__`, `CaseState.__delattr__` | structural write-path closers | Entered only by a refused write. P5 exercised `__setattr__` from the (untraced) parent and got `FrozenProjectionError`. Their *absence from the happy path* is the guarantee. |
| `contract.py: ImmutableProjection.__hash__ / __repr__` | dunder | identity-hash and display; no e3 path needs either. |
| `contract.py: ConvergencePredicate.__call__`, `build_adapter.py: BuildAdapter.hand_off / collect` | Protocol declarations (`...` bodies) | The types P9 READS. Their concrete implementations were exercised. |
| `contract.py: ImmutableProjection.projected_field_names` | oracle-read affordance | Called by the parent for P6/P7 (untraced by design); its docstring says exactly that. |
| `semantic_boundary.py: reset_fidelity_referents` | test-isolation affordance | Docstring: "Test isolation only." |
| `post_build_proof.py: evidence_ref` | one address form, live e3 path NOT STAGED in this run | Used by `post_build_proof.py:271` when a finding's evidence dependency stops resolving in the repo. Staging it means withholding a cited repo file (WS9's test copies the repo minus one file). This run did not mutate the working tree. Under R10-2 the evidence-vanished shape has no reactivation path anyway. |
| `write_authority.py: Assignment.field` | **dead accessor** | A `@property` referenced **nowhere** — not in `lane2/`, not in any `test_lane2_*.py`. Two lines. Not routing/policy machinery, so not a P11a-ii falsifier, but it is unexercised generality by the oracle's own words. Disposition for the reviewer: delete in a follow-up (outside WS12's outputs). |

None of the thirteen is a policy DSL, a rule engine, a capability registry or a routing construct. P11a-ii PASSES; the dead accessor is the only item with no path at all.

**Observed, not a finding (R10-3):** status `reopened` held through the re-presented gate on both A and B; the pending gate was a store fact readable through `list-pending-gates`. After grant #2 case A read `open`, as cycle 1 did after grant #1.

**Observed, not a finding (R10-2):** case C's refusal names the unbuilt path and persisted nothing. The evidence-vanished-on-unchanged-basis shape was not staged (see F-2 `evidence_ref`).

---

## 5. Can this proof fail? — mutation test of the harness

Nine defects injected against the shipped types, source, sidecar, ruling YAML, referent and baseline; `--checks-only` re-read the same persisted store each time; every file restored and verified byte-identical by sha256.

| # | Injected defect | Expected | Observed |
|---|---|---|---|
| M1 | `selected_route: str \| None = None` on `CaseState` | P6 FAIL | exit 1 — **caught UPSTREAM by WS3**: `write_authority._check_table()` refuses to import ("authority table drift: whole fields {'selected_route'}"). The package would not load. |
| M1b | M1 + a matching `Assignment("selected_route", _D)` row + row count 23 (three edits: the table itself widened) | P6 FAIL | **P6 FAIL** ("CaseState has field 'selected_route'"; "route/selection-shaped") and P11a-ii FAIL (fields 18). |
| M2 | `from sgsl.assembler import semantic_mediation as _sm` + a call in `resume.py` | P4 FAIL | **SURVIVED on the first run** — the call-site count matched the bare name only. Fixed: aliases resolved; the set of modules importing `sgsl.assembler` must be exactly `{semantic_boundary.py}`. Re-run: **P4 FAIL** naming `resume.py:165` and the second importer. |
| M2b | `import sgsl.assembler as _asm` + `_asm.semantic_mediation(...)` | P4 FAIL | **P4 FAIL** (both lines). |
| M3 | `convergence.py` imports `lane2.build_adapter` | P9 FAIL | **P9 FAIL**. |
| M4 | `def route_dispatch_table()` appended to `eligibility.py` | P11a-ii FAIL | **P11a-ii FAIL (NON-DISCRETIONARY)** — generic-machinery name `dispatch_table`. |
| M5 | first byte of `PRD-096-baseline-hashes.sha` altered | AC-20 FAIL | **AC-20 FAIL**. |
| M6 | the two competing sites SWAPPED in the real sidecar | P7 FAIL | **P7 FAIL**, plus P5 FAIL (a fresh Lane 1 call on the mutated "current" basis no longer reproduces the persisted projection — correct: that limb measures exactly this) and AC-20 FAIL (Lane 1's own `test_sgsl_assembler.py` rejected the mutated sidecar). |
| M7 | `"contested"` → `"settled"` in the boundary referent dump | P5 FAIL | **P5 FAIL** ("differs from the value Lane 1 RETURNED"). |
| M8 | `reopen_policy: automatic` appended to the steward ruling YAML | P11a-i FAIL | **P11a-i FAIL (NON-DISCRETIONARY)**. |

One of nine survived on first contact and was fixed before this document was written — the arc's lesson ("does this pass?" and "can this fail?" are different questions) held once more, and on the check that guards the AC-2 boundary of all places.

**Harness defects found while running, all self-found, all fixed before the results above:** (i) P7 addressed the sidecar's authority facts at a wrong key path (`authority_state`, then `regulation.authority_site`; the sidecar places them at `governance_binding.authority_site`) — the check raised `KeyError`, i.e. failed loudly; (ii) AC-20 hashed the immutable set in Python sort order, which puts `sgsl/__init__.py` first while the EXEC's shell glob (locale collation) does not — the check now runs the gate's own shell command; (iii) the child-output parser read one line, but the shipped CLI pretty-prints JSON across lines; (iv) the killed suspender never flushed its trace (its `with` block never exits) — the trace is now flushed before the child blocks, otherwise P11a-ii would have under-counted intake/join/suspend; (v) the `__start__` input checkpoint carries no `case` channel and must be skipped when walking the lineage.

---

## 6. What this run did NOT verify, stated plainly

- **The moved basis was injected at Lane 1's loader path** (`load_graph.SIDECAR_PATH` in the acting child). Lane 1 read a real alternate file through its real loader and validator; but the redirect is still an injection. A graph that actually evolves between persistence and check was not available.
- **Cross-process resume through one sqlite file is PROBE-ONLY** (WS11 E3-R5; re-observed 4× here — three grants delivered by a new process after the suspending process was SIGKILLed, one re-grant after a re-suspension in another process). The OSS surface documents `SqliteSaver` persistence and `Command(resume=)` separately, not their composition.
- **No-argument mode uses a stand-in consumer** (`--as-pipeline`, a separate process importing nothing from `lane2`) so the script-test gate loop can run this file. The externally-consumed run is `oracle-proof-20260905-build`; the stand-in run records itself as a finding on P9 so the two are never confused.
- **The evidence-vanished-on-unchanged-basis shape was not staged** (would require withholding a repo file). Its address form `evidence_ref` is therefore unexercised (F-2). R10-2 gives that shape no reactivation path regardless.
- **Concurrency** (two coordinators acting on one case at once) was not exercised.
- **SIGKILL durability** rests on `langgraph-checkpoint-sqlite` committing per write (`cursor(transaction=True)` commits on close, read in the pinned source); observed 3/3, not documented on the OSS surface — probe-only.
- **`git hash-object` glob order is locale-dependent.** The gate's own shell form was used; a host with a different collation could order `__init__.py` differently and fail `containment-comparison` for a reason unrelated to content. Recorded, not fixed (the gate belongs to EXEC-097, not WS12).

---

## 7. Gates for Phase 11 (DEC-097-9: runner + exit code)

| Gate | Command | Exit |
|---|---|---|
| script-test (all 11 modules, POSIX loop, O-2 guard first) | `sh` loop over `./.venv/bin/python test_lane2_*.py` | **0** — `verify_lane2_script_tests.py` 0; boundary 7/7; contract 10/10; convergence 9/9; eligibility 8/8; human_gate 10/10; join 9/9; **oracle_proof 15/15**; post_build_proof 8/8; reopening 7/7; resume 7/7; write_authority 10/10 |
| containment-comparison | `git hash-object sgsl/*.py …SCHEMA… \| diff - …baseline-hashes.sha` | **0** |
| requirements-delta | `./.venv/bin/python verify_requirements_delta.py` | **0** |
| runtime-pin | `./.venv/bin/python verify_lane2_runtime_pin.py` | **0** |
| sgsl-regression (system `python3`) | governance_binding, sgsl_assembler, sgsl_parity, steward_report, validate_regression | **0, 0, 0, 0, 0** |
| EXEC-097 validator | `validate-execution-spec.py` | PASS, structural + governance |
| artifact-review | this document + `test_lane2_oracle_proof.py` | **HUMAN** |

WS12 touched no `lane2/*.py` file and no Lane 1 file. Outputs: `tools/organism-graph/test_lane2_oracle_proof.py` (1179 lines, stdlib + the pinned runtime + `pyyaml` from the Lane 1 baseline; no new dependency) and this document.

---

## 8. Hand-off to WS_EFFICACY (Phase 12)

The reviewer accepts or rejects the exemplar **against the frozen oracle**, using this run as evidence. Specifically to rule on: **F-1** (P10 whole-field succession under R10-1 — accept the reading, or route an Appendix C widening); **F-2** (the dead accessor `Assignment.field` — delete in a follow-up, or leave); and to confirm that the oracle was **not narrowed** during the build (the oracle file's amendment log still ends at PF-1; no predicate text changed; this run reads the frozen text and records its readings as findings rather than editing them). The persisted store can be re-read by anyone with `--checks-only`; the walk can be repeated from scratch with `--await-pipeline` and a consumer of the reviewer's choosing.
