# Lane 2 `e3` Human Efficacy Review — EXEC-097 WS_EFFICACY (terminal gate)

**Workstream:** EXEC-097 WS_EFFICACY (Phase 12) — Human efficacy review: accept the exemplar against the oracle
**Gate:** `decision-approved` — **HUMAN, TERMINAL** (`human_authority: true`, `executor_role: preparer`, ADR-067-A §1.5)
**Artifact under review:** the Lane 2 `e3` coordination exemplar — `tools/organism-graph/lane2/` (11 modules) + `tools/organism-graph/test_lane2_oracle_proof.py`, as committed at `bae6186b` on `feat/org-graph`
**Standard:** `00-authority/LANE-2-E3-PROOF-ORACLE.md` — FROZEN 2026-09-02, blob `e1131e38…`, read directly
**Evidence:** `90-status/LANE-2-E3-ORACLE-PROOF-RUN.md` (WS12) + the persisted store `tools/organism-graph/lane2/.cases/oracle-proof-20260905-build/` (git-ignored; this machine)
**Hypothesis under test (FIB §Q, verbatim):** *Can `semantic_mediation(e3)` produce a small, durable, governed coordination path to bounded execution intent — and can successful execution return without being mistaken for governed resolution?*
**Date prepared:** 2026-09-05
**Precedents mirrored:** `agentic-harness/90-status/PRD-094-efficacy-review.md` (WS8, signed 2026-08-13); EXEC-095 WS_EFFICACY (accepted 2026-09-01); `SGSL/90-status/ASSEMBLER-EFFICACY-REVIEW.md` (EXEC-096)

> **SIGNED 2026-09-05 — gate GRANTED. WS_EFFICACY: PASS. Exemplar ACCEPTED against the frozen oracle.** See §11. F-1: R10-1 succession interpretation ACCEPTED. F-2: delete `Assignment.field` in a separate follow-up. Known limits (§8) accepted as recorded. **Arc disposition: STOP HERE.**
> §0–§9 are the evidence the signature rests on, not the approval itself. The preparer ruled on nothing; the rulings in §11 are the human's.

**Companions invoked (F-5):** **writing-defect-reports** (prep only — every claim below was re-derived against the tree or the persisted store before it was written; the one probe that first misled is recorded in §0 rather than quietly repaired). **`companion_overrides: []`** — none applied. **context7: no fetch required — this record writes NO new runtime sentence.** Every statement about the pinned runtime's behaviour below is either (a) quoted from WS12's proof-run document, whose own F-5 line records its 2026-09-05 fetch of `/websites/langchain_oss_python_langgraph` (add-memory, checkpointers, graph-api "Resuming a graph after an interrupt", interrupts, persistence), or (b) a read of the persisted store's recorded facts. The preparer added no claim of its own about what LangGraph does.

---

## 0. How this record was produced

Every row below was **re-derived from source at this gate** — the gates re-run, the store re-read, the code re-grepped, the oracle's git history re-walked — not copied from the checkpoint or from WS12's own proof-run document. A terminal gate that trusts the report it is reviewing verifies nothing, and this arc's recorded teaching point is exactly that failure mode: *all four defects the Lane 1 build caught in itself were found by checking the artifact against something outside the build.*

What the preparer did **not** do: edit any `lane2/*.py`, `sgsl/*`, test, oracle, PRD or EXEC file. Rule on F-1 or F-2. Write a runtime claim. The only file created is this one.

**One probe misled on first contact, and is recorded rather than repaired silently.** Checking F-2's claim that `write_authority.Assignment.field` is referenced nowhere, a grep for `.field` over `lane2/` and the tests returned three hits — all of them the docstring phrase *"a bare `case.field = value` raises"*, prose about the threat T3 write-path closer, not a call. A substring probe cannot tell an accessor call from a sentence about one. Re-run excluding that phrase and the `fields`/`field_names`/dataclass-`field(` forms, the count of real usages is **zero** in every `.py` file; the only remaining hits are inside the git-ignored `oracle-proof-results.json` stores, which *report* the construct as unexercised. That is the identical shape PRD-094's terminal review recorded for its own first-draft sibling-hazard probe. The claim stands; the method needed correcting.

**Result: every gate exit 0; 15/15 checks re-read from the WS12 store; 15/15 on a fresh independent walk; oracle blob unchanged since its single commit.**

---

## 1. Gates re-run at this gate (DEC-097-9 / AC-21: runner + exit code, never a pass count)

All commands run 2026-09-05 from `tools/organism-graph/` (spec validation from the repo root), output redirected to files and read selectively.

| Gate | Command (canonical form) | Exit |
|---|---|---|
| O-2 guard (script-test precondition) | `./.venv/bin/python verify_lane2_script_tests.py` | **0** |
| script-test — 11 modules, POSIX loop | `for f in test_lane2_*.py; do ./.venv/bin/python "$f" \|\| exit $?; done` | **0** — boundary 0 · contract 0 · convergence 0 · eligibility 0 · human_gate 0 · join 0 · **oracle_proof 0** · post_build_proof 0 · reopening 0 · resume 0 · write_authority 0 |
| requirements-delta (O-1) | `./.venv/bin/python verify_requirements_delta.py` | **0** |
| runtime-pin (AC-18) | `./.venv/bin/python verify_lane2_runtime_pin.py` | **0** |
| containment-comparison (AC-20 pre-image) | `git hash-object sgsl/*.py …SEMANTIC-MEDIATION-SCHEMA-v0.yaml \| diff - …PRD-096-baseline-hashes.sha` | **0** |
| sgsl-regression — SYSTEM `python3`, deliberately | `python3 test_sgsl_parity.py` · `test_sgsl_assembler.py` · `run_golden.py` · `test_steward_report.py` · `test_governance_binding.py` | **0 · 0 · 0 · 0 · 0** |
| EXEC-097 validator | `python3 .claude/skills/build-pipeline/scripts/validate-execution-spec.py docs/21-exec-spec/EXEC-097-…md` | **0** — "Structural + Governance Validation PASSED" |
| oracle `--checks-only` over the **WS12 store** | `./.venv/bin/python test_lane2_oracle_proof.py --checks-only --workdir lane2/.cases/oracle-proof-20260905-build` | **0** — 15/15 (14 oracle + AC-20) |

Two interpreters on purpose: Lane 2 needs the venv (langgraph); Lane 1 regression runs under system `python3` so that a Lane 2 dependency leaking into Lane 1 would surface as a failure rather than be hidden by the venv.

**A fresh, independent walk also ran at this gate.** The script-test loop's no-argument invocation of `test_lane2_oracle_proof.py` performed the whole three-case walk again from scratch — new store `lane2/.cases/oracle-proof-20260905T092902Z/`, new SIGKILLs, new CLI subprocesses, stand-in consumer — and scored **15/15, exit 0**, with the same two PASS-WITH-FINDINGS rows and the same five unclassified P11a-ii names. The exemplar's behaviour is reproducible on demand, not a one-time artifact.

---

## 2. The oracle was NOT narrowed — mechanical proof

Oracle rule 3 permits widening only. Three independent reads, none of them WS12's word for it:

1. **Amendment log, parsed.** `## Post-freeze amendment log` contains exactly one row: **PF-1**, 2026-09-02, target "P10 supporting note only — **predicate text unchanged**", authority "Human scope authority". Its own rationale states it *widens* P10's evidentiary requirement (the runtime mechanism becomes subject to pin verification instead of asserted).
2. **Git history, walked.** `git log --follow` on the oracle file returns **one commit** — `a4e936c9`, 2026-09-02, the Phases 0–4 design commit — and that commit already contains PF-1. `git diff a4e936c9 HEAD -- <oracle>` is **empty (0 changed lines)**. The working tree is clean for the file. Its blob at HEAD is `e1131e38a3de09e40e647bd738fb412cf732058e`.
3. **Predicate text, diffed.** Every line beginning `**P`, `*Claim:*`, `*External check:*` or `*Falsified by:*` extracted from the first-commit blob and from HEAD: **identical**.

The oracle has never been edited since the commit that froze it. WS12 read the frozen text and recorded its readings as findings (F-1) instead of editing the predicate. **Confirmed.**

---

## 3. The fourteen checks, re-read from the persisted store

`oracle-proof-results.json` in the WS12 store (walk window 2026-09-05T08:39:27Z → 08:40:01Z, Python 3.14.6) holds 15 result entries; `--checks-only` re-derived all 15 from `cases.sqlite` at this gate. Verdicts as persisted and as re-read:

| # | Persisted verdict | Re-read at this gate | What was read (external to the Lane 2 build) |
|---|---|---|---|
| P1 | PASS | PASS | the case at every bound checkpoint in `cases.sqlite` |
| P2 | PASS | PASS | case B derivation record at proof vs reopen checkpoint; 7 of 9 findings byte-equal to intake |
| P3 | PASS | PASS | 9 findings from 3 producer identities, 1 contradiction mark, both sites present, `authoritative_site: null` |
| P4 | PASS | PASS | AST of shipped `lane2/*.py`: `p4_call_sites = ["semantic_boundary.py:140"]`, `p4_assembler_importers = ["semantic_boundary.py"]` |
| P5 | PASS | PASS | persisted projection == `referent-A-intake.json` (what Lane 1 RETURNED) == fresh Lane 1 call on sidecar 0.1.0; divergence detected at act 2 |
| P6 | PASS | PASS | `dataclasses.fields(CaseState)` = 17 fields (`p6_case_state_fields`); no route/select/rank/settled/chosen/prefer name; reachable types walked |
| P7 | PASS | PASS | sidecar `observed_competing_sites` = `[rpc_close_rating_slip, mint_points_rpc]` == persisted order |
| P8 | PASS | PASS | every gate/proof act traced to a fresh revalidation act; basis per act `[0.1.0, 0.1.0, 0.2.0, 0.2.0, 0.2.0]` |
| P9 | PASS | PASS | `p9_converge_signature = (case_state: CaseState, obligations: tuple[Obligation, ...]) -> Convergence`; adapter substituted; consumer = /build |
| **P10** | **PASS_WITH_FINDINGS** | PASS_WITH_FINDINGS | superseded intent/result/proof read by id from the lineage; **F-1** (§7) |
| **P11a-i** † | **PASS** | **PASS** | steward ruling YAML read directly — 32 top-level keys, none naming suspend/resume/join/reopen/checkpoint |
| **P11a-ii** † | **PASS_WITH_FINDINGS** | **PASS_WITH_FINDINGS** | `p11a_ii_defined = 125`, `exercised = 112`, `unexercised = 13` (5 unclassified by the harness); **F-2** (§7) |
| **P11b** † | **PASS** | **PASS** | `p11b_statuses_newest_first`: `closed` appears once, at the final checkpoint only; a `success` result left the case `awaiting_post_build_proof`, then `reopened` |
| P12 | PASS | PASS | `p12_semantic_basis_final`: basis 0.2.0 by act 4, `gate_decisions[0].superseded: true`, `[1].superseded: false` |
| AC-20 | PASS | PASS | `ac20 = {containment 0, requirements_delta 0, sgsl_assembler(system python3) 0, "sgsl/* performs no direct filesystem I/O"}` |

† non-discretionary. **Score re-derived: 14/14 oracle checks discharged; 12 PASS, 2 PASS-WITH-FINDINGS, 0 FAIL. The three non-discretionary checks PASS. The exemplar is not falsified.**

---

## 4. The three non-discretionary checks — re-verified from evidence, not prose

These are the ones whose failure would falsify the exemplar outright (oracle rule 4). Each was checked against the persisted `evidence` block, not against §3 of the proof-run doc.

**P11a-i — coordination value.** The store's `p11a_i_ruling_top_keys` lists the 32 top-level keys of `steward-ruling-loyalty-accrual-governance-v0.yaml`. None is a time, suspension, join, reopening, checkpoint or intent/result construct. The case A lineage (`p11b_statuses_newest_first`, 16 checkpoints) shows three behaviours the ruling has no field to express: `suspended_for_human_gate` across a SIGKILLed process; `reopened` ×5 after a basis move; two grants on two bases with the first retained as superseded evidence (`p12_semantic_basis_final.gate_decisions`). **Holds.**

**P11a-ii — smallness.** 125 defined constructs, 112 entered by the traced e3 walk, 13 not. The harness auto-classified 8 (write-path closers `__setattr__`/`__delattr__`/`__setitem__`/`CaseState.__delattr__`; dunders `__hash__`/`__repr__`; Protocol stub `ConvergencePredicate.__call__`; test affordance `reset_fidelity_referents`) and surfaced 5 as `p11a_ii_unexercised_unclassified`: `BuildAdapter.collect`, `BuildAdapter.hand_off` (Protocol declarations — the types P9 reads; their concrete implementations were traced), `ImmutableProjection.projected_field_names` (oracle-read affordance, called by the untraced parent), `post_build_proof.evidence_ref` (live path not staged), `Assignment.field` (dead). The name scan for `registry`/`rule_engine`/`policy_dsl`/`router`/`dispatch_table`/`plugin` found nothing; `RouteAuthorization is HumanGateGranted` (`contract.py:420`), `DeterministicSingleton` appears only in a docstring naming it as *not built*. No policy DSL, rule engine, capability registry or routing construct exists. **Holds — with F-2 for the human.**

**P11b — execution success is not resolution.** `p11b_statuses_newest_first` = `[closed, awaiting_post_build_proof, executing, open, open, reopened ×5, awaiting_post_build_proof, executing, open, suspended_for_human_gate ×3]`. Reading oldest-first: recording a `success` result moved the case to `awaiting_post_build_proof`, and the failed proof moved it to `reopened`; `closed` is reached only after proof #2 on cycle 2. Case C (a `failure` result under a still-current grant) went `reopened` and its reopen was refused by name with nothing persisted. The negative case was **run**, not asserted. **Holds.**

---

## 5. PRD-096 §8 Definition of Done — every unchecked item, re-derived

The four audit rows were already checked in the PRD. The fourteen open rows:

| DoD item | Status | Re-derived from |
|---|---|---|
| AC-1…AC-21 verifiable, each proof reading an artifact outside this build | **substrate GREEN** | §3 — every check names its external artifact; AC-20 and AC-21 in §1; AC-2/AC-7/AC-10/AC-12/AC-14/AC-18/AC-19 below |
| **Gate L2-H1** — HG-1…HG-4 ratified individually before implementation | **PASSED** | `00-authority/GATE-L2-H1-RATIFICATION-RECORD.md`: "Ratified 2026-09-03 by the human scope authority · Disposition PASS · HG-1…HG-4 ratified individually"; HG-2 (`granted_by`) "PASS, with limitation" (attribution, not non-repudiation — PRD §C.7) |
| **AC-14** named in code: `RouteAuthorization` has exactly one constructible variant; projected subtree structurally immutable, rejection tested | **GREEN** | `contract.py:383 class HumanGateGranted`, `:420 RouteAuthorization = HumanGateGranted`; `ImmutableProjection` (`:111`) closes `__setattr__`/`__delattr__`/`__setitem__`; P5 observed `FrozenProjectionError` on a write; `test_lane2_contract.py` exit 0 |
| **AC-10** named in code: convergence signature cannot accept `ExecutionResult` | **GREEN** | live `inspect.signature(converge)` at this gate = `(case_state: CaseState, obligations: tuple[Obligation, ...]) -> Convergence` |
| **AC-12** run, not asserted | **GREEN** | §4 P11b — negative case run in cases A and C |
| **AC-2** one-call-site invariant | **GREEN** | `grep -rn "semantic_mediation(" lane2/*.py` → one code hit, `semantic_boundary.py:140`; the other two are docstrings. Persisted `p4_call_sites` agrees. Mutation M2/M2b (aliased second callers) FAIL the check |
| **AC-7** stale-decision case run | **GREEN** | `p12_semantic_basis_final.gate_decisions[0]` = grant on checkpoint `1f1a9054-…`, `superseded: true`, still readable; `[1]` `superseded: false`; grant #2 was required after the move, so `HumanGateGranted` was not constructed from the superseded decision |
| No AC leans on `sgsl_basis` as identity | **GREEN (by inspection)** | `p6_reachable_types.SgslBasis = [graph_version, ruling_schema_version]` — two version strings, no digest; P5 compares against the boundary referent and a real Lane 1 call, never against `sgsl_basis` |
| **AC-19** determination recorded before implementation | **GREEN** | `30-reference/LANE-2-E3R6-DETERMINATION-AND-REEXAMINATION.md`: "DETERMINATION: E3-R6 is not load-bearing. ADR-067-B §2.8 FIRES" → "GATE_R6 — PASS: SELECTION SURVIVES" on a narrowed rationale (R3/R4/R5 + narrowness); standing consequence: any claim the runtime was chosen for fork/replay is superseded |
| **AC-18** pin recorded, packet re-verified | **GREEN** | `30-reference/LANE-2-RUNTIME-PIN-RECORD.md`; `verify_lane2_runtime_pin.py` exit 0; langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 / Python 3.14.6; four behaviours remain PROBE-ONLY (§8) |
| Placement bars (AC-20) | **GREEN** | `tools/organism-graph/lane2/` is a sibling of `sgsl/`, not inside it; checkpoint store = a sqlite file under `lane2/.cases/`, not the PT-2 application database; containment diff exit 0 |
| All test gates cite runner + exit code (AC-21) | **GREEN** | §1 of this record; `verify_lane2_script_tests.py` (O-2 guard) exit 0 |
| Proof run against the frozen oracle, read directly; three non-discretionary checks | **GREEN** | §3, §4 |
| Oracle not narrowed | **GREEN** | §2 |
| **Human efficacy review accepts the exemplar** | **← THIS GATE** | §10–§11 |

---

## 6. Carried constraints, checked in the shipped code

| Constraint | Mechanically checked | Result |
|---|---|---|
| DEC-097-1 projection preserves typed structure, structurally unwritable | `ImmutableProjection(Generic[T])` at `contract.py:111` — docstring "PRESERVES the wrapped object's typed structure … WHY NOT AN OPAQUE MAPPING"; `p7_projection_fields` lists 26 typed names visible through it | holds |
| DEC-097-2 boundary referent captured | `referent-{A,B,C}-intake.json` present in the store; P5 compares against them | holds |
| DEC-097-6 reopen re-invokes no capability | `reopening.py` imports `contract`, `convergence`, `eligibility`, `human_gate`, `write_authority` only — no `join`, `semantic_boundary`, `resume`, `sgsl`, `langgraph`; P2 `revalidation_log` did not grow across reopen | holds |
| DEC-097-7 exactly one `semantic_mediation` call site | one code hit (`semantic_boundary.py:140`); one `sgsl.assembler` importer | holds |
| DEC-097-8 one `RouteAuthorization` constructor; no `DeterministicSingleton` | `RouteAuthorization = HumanGateGranted`; the only `DeterministicSingleton` token is a docstring stating it is not built | holds |
| DEC-097-10 `granted_by` explicit, never ambient | `grep "^import os\|^import getpass\|^import pwd\|^import subprocess" lane2/*.py` → **no hits**; every textual mention of `$USER`/`getlogin`/`getpass` is a docstring prohibiting it | holds |
| DEC-097-11 nothing non-idempotent before `interrupt()` | `human_gate.py` module docstring lines 34–54: "record — INSIDE the restarted node, AFTER `interrupt()` returns … ONE `append()`. Nothing non-idempotent precedes `interrupt()`"; `test_lane2_human_gate.py` exit 0 | holds (as documented and tested; the preparer adds no runtime claim of its own) |
| O-1 no new runtime dependency | `verify_requirements_delta.py` exit 0 | holds |
| AC-19 / GATE_R6 standing consequence | R6 record §"SELECTION SURVIVES" on R3/R4/R5 + narrowness; the proof-run doc does not cite fork/replay as a selection reason | holds |

---

## 7. Findings for the human to rule on (oracle rule 4) — framed, not decided

### F-1 — P10 "overwrote" vs whole-field succession of `execution_intent` / `execution_result` / `post_build_proof`

**What was observed.** Cycle 2's intent (route `investigation`), result and conformant proof succeeded cycle 1's values *in the same three single fields* on the current case. Every cycle-1 position remains readable **by id** from a reference the current case carries: the invalidation mark addressing `execution_result[<intent#1 ref>]` embeds intent #1's checkpoint id; the mark on `human_gate_decisions[0]` names the superseded grant by index; the proof's `revalidation_act` indexes the log. The five collections that carry the lawful path (`capability_findings`, `contradiction_marks`, `human_gate_decisions`, `revalidation_log`, `invalidation_marks`) are append-only and were observed to be prefixes of the current case. WS12 tested P10 against **R10-1** (human ruling 2026-09-04: whole-field succession is *not* overwriting; the lawful path is what GATE_R6 §2 enumerates) and recorded PASS-WITH-FINDINGS. The frozen predicate text says *"rolled back, overwrote, or discarded the prior lawful path."*

**Options — the reviewer picks one:**

| Option | Meaning | Consequence |
|---|---|---|
| **(a) Accept the R10-1 reading** | "Prior lawful path" = the append-only collections + additive marks + the checkpoint lineage; whole-field succession with by-id readability satisfies P10 as frozen. | P10 → PASS. No document changes. R10-1 stands as the authoritative interpretation for any future e3 reading of P10. |
| **(b) Route an Appendix C WIDENING** | The reviewer reads P10 as requiring `execution_intent` / `execution_result` / `post_build_proof` to be append-only tuples on `CaseState` itself. | This is a PRD-096 Appendix C amendment (three field reclassifications) and a re-run of Gate L2-H1's field-authority ratification — **never a Lane 2 act**. It widens what the case must carry, so it is admissible under oracle rule 3. The exemplar would remain accepted-with-findings pending that amendment; the oracle text itself stays unchanged. |

**What the preparer notes without ruling:** the by-id readability was *exercised* (P10 read intent #1, result #1 and proof #1 at their checkpoints), so option (b) would change the *shape* of the record, not recover any evidence currently unreadable.

### F-2 — P11a-ii: thirteen constructs the e3 walk did not enter

Twelve of the thirteen have a stated reason to exist that is not "generality": write-path closers are *supposed* to be absent from the happy path; dunders and Protocol stubs are declarations; `projected_field_names` is the oracle's own read affordance; `reset_fidelity_referents` is test isolation; `evidence_ref` is the address form for the evidence-vanished shape, which R10-2 says has no reactivation path and this run deliberately did not stage (it would mutate the working tree). **The one construct with no path at all is `write_authority.Assignment.field`** — a two-line `@property` (`write_authority.py:140–142`, returns `self.path.split("[")[0]`) referenced by nothing in the package or the tests (re-verified at this gate, §0). It is not routing or policy machinery, so it is not a P11a-ii falsifier; it is unexercised generality by the oracle's own words.

**Options — the reviewer picks one:**

| Option | Meaning | Consequence |
|---|---|---|
| **(a) Delete in a follow-up** | Remove the property in a small commit after this gate. | Strictest reading of "unexercised generality is the finding". Touches `lane2/write_authority.py` (a WS3 output), so it is a post-arc housekeeping commit under the standing script-test + O-2 gates — not a WS12 or WS_EFFICACY output, and not an expansion. 125 → 124 defined constructs. |
| **(b) Leave, recorded** | Accept it as a two-line accessor with a recorded disposition. | P11a-ii stays PASS-WITH-FINDINGS on the record; nothing changes. The next reader of the results JSON will see the same five unclassified names. |

**And a confirmation, not an option:** the reviewer confirms that none of the thirteen is a policy DSL, rule engine, capability registry or routing construct — the name scan found none and the deferred `DeterministicSingleton` was not built.

---

## 8. What was NOT verified — carried forward honestly

From WS12 §6, re-stated here so the signature does not overclaim:

- **The moved basis is an injection at Lane 1's loader path** (`load_graph.SIDECAR_PATH` redirected in the acting child to a version-bumped or site-dropped copy). Lane 1 really ran and really returned a different envelope, but no naturally evolved graph was available.
- **Cross-process resume through one sqlite file after SIGKILL is PROBE-ONLY** — observed 4× in the WS12 walk and again in the fresh walk at this gate; not documented as a composition on the OSS surface. So are the other three pinned behaviours the retro-sourcing pass named (rejected resume value replayed; pending-interrupt supersession; interrupt drop on a suspended thread). **Any pin bump must re-probe all four before the resume path is trusted.**
- **The evidence-vanished-on-unchanged-basis shape was not staged** (would withhold a repo file); `evidence_ref` is therefore unexercised. R10-2 gives it no reactivation path regardless.
- **Concurrency** (two coordinators on one case) was not exercised.
- **No-argument mode's consumer is a stand-in**; the externally-consumed run is `oracle-proof-20260905-build` (consumer = the EXEC-097 Phase 11 /build session, which read three intent documents and wrote three result documents). The stand-in records itself as a P9 finding so the two are never confused.
- **`git hash-object` glob order is locale-dependent** — the containment gate could fail on a host with different collation for a reason unrelated to content. Recorded; belongs to EXEC-097's gate definition, not to any workstream output.
- **Persisted stores are git-ignored** and exist only on this machine. The walk is reproducible from scratch (`--await-pipeline` + a consumer of the reviewer's choosing), which is the durable form of the evidence.

---

## 9. Where the arc stops

This gate **ends the Lane 2 `e3` exemplar arc.** The ratified `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE` opened the Lane 2 subsection of `FIB-software-governance-semantic-layer-AUTHORITATIVE` **§13** for exactly one bounded exemplar — Loyalty / RS→Loyalty `e3` coordination — and nothing further. `assert_exemplar_scope()` / `EXEMPLAR_SEAM_ID == "e3"` refuse any other edge at runtime; widening means opening a gate, never editing that guard. A second seam, a reusable coordination framework, cross-case scheduling, adopting a LangGraph-style orchestration *platform* (as opposed to the embedded MIT OSS library the FIB accepted), or any Lane 3 responsibility inside Lane 2 is **expansion** and requires a successor FIB or an amendment. Lane 3's subsection of that §13 remains closed. Signing below authorizes none of it.

---

## 10. What remains the human's — the asks

To sign, the reviewer confirms each of the following. The preparer has assembled the substrate for every one; none is decided here.

1. **The exemplar is accepted against the frozen oracle**: 14/14 checks discharged, 0 FAIL, the three non-discretionary checks (P11a-i, P11a-ii, P11b) PASS — read from §3/§4 and, if desired, re-read with `--checks-only`.
2. **Both hypothesis halves hold** (FIB §Q): Half 1 — a *small* (P11a-ii) *governed coordination path* that added value the static ruling cannot express (P11a-i); Half 2 — successful execution did not close the case (P11b, run).
3. **The oracle was not narrowed** (§2): one commit, zero diff since freeze, amendment log ends at PF-1 (a widening).
4. **F-1 ruling**: accept the R10-1 whole-field-succession reading of P10 **(a)**, or route an Appendix C widening **(b)**.
5. **F-2 ruling**: delete `Assignment.field` in a follow-up **(a)**, or leave it recorded **(b)**; and confirm none of the thirteen unexercised constructs is generic routing/policy machinery.
6. **The NOT-verified list (§8) is accepted as the record's stated limits**, in particular that four pinned runtime behaviours remain probe-only.
7. **PRD-096 §8 DoD** is complete on signature (§5 — every row GREEN except this one).
8. **The arc stops here** (§9): nothing behind SGSL FIB §13 is opened by this signature.

---

## 11. Signature

> **GATE `decision-approved` — WS_EFFICACY (EXEC-097 Phase 12)**
>
> **WS_EFFICACY: PASS**
> **Exemplar: ACCEPTED**
> **Oracle narrowed: NO**
>
> **F-1: R10-1 succession interpretation ACCEPTED** — option (a). Whole-field succession of `execution_intent` / `execution_result` / `post_build_proof` with by-id readability from the current case satisfies P10 as frozen. No Appendix C amendment. R10-1 stands as the authoritative interpretation.
> **F-2: DELETE `Assignment.field` in a separate follow-up** — option (a). A housekeeping commit under the standing script-test + O-2 gates, outside this workstream's outputs. None of the thirteen unexercised constructs is generic routing/policy machinery.
>
> **Known limits: ACCEPTED AS RECORDED** (§8).
> **Arc disposition: STOP HERE** (§9). Nothing behind SGSL FIB §13 is opened by this signature.
>
> Disposition: **GRANTED**
> Signed by: the human scope authority (verbatim ruling received 2026-09-05, recorded by the preparer)
> Date: 2026-09-05

*The eight asks of §10 were confirmed in the ruling above. PRD-096 §8 DoD is complete on this signature. The Lane 2 `e3` exemplar arc — EXEC-097, Phases 0–12 — ends here.*
