# Authority Chain & Artifact Map

Use this to point any session at the right authoritative file — and away from the stale ones.

## Authority chain (higher wins on conflict — README §"Authority chain")

**Base arc:**
```
0. FIB-constitutional-graph-steward            ROOT SCOPE (in/out, ruling shape, §16 gate)
1. ORG-GRAPH-PHASE-LEDGER-001                  SEQUENCING (phase gates; "v0" = Phases 0–4)
2. PRD-H-constitutional-graph-steward-v0       REQUIREMENTS & ACCEPTANCE
   + PRD-H-P4-steward-ruling-skill-v0          Phase-4 requirements (delivered; gate-passed 2026-07-09)
3. static-dynamic-graph-directive (§4.4)       the steward_ruling SHAPE + static/dynamic model
4. ORG-GRAPH-P3/P4 plans + briefs              per-phase execution detail
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1      the frozen ID join-key namespace (sole ID authority)
   ── ARC + RESEARCH are NON-authoritative (compass only)
```

**Governance retrofit (EXEC-094) — its own chain, entered through base-arc §16:**
```
0. FIB-org-graph-governance-retrofit           ROOT SCOPE (ratified 2026-08-12; §13 expansion gate)
1. ADR-064  ruling-schema re-freeze            the contract change (v0.0 -> v0.1.0)
   ADR-065  observed-vs-ratified firewall      observation_status ⟂ authority_status
2. SEC-NOTE-ORG-GRAPH-RETROFIT                 controls C2/C5/C6/C8/C9 + Disposition Amendment 1
3. PRD-094 -> EXEC-094-...-PATCHED             requirements -> execution (COMPLETE 2026-08-13)
4. ORG-GRAPH-REFREEZE-RATIFICATION-RECORD      the WS3 constitutional act
```
Exact paths (verified on disk 2026-08-13):
- `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md` — note the filename is *governance*-ruling-schema, not steward-ruling-schema
- `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md`
- `docs/30-security/SEC-NOTE-ORG-GRAPH-RETROFIT.md` → `#disposition-amendment-1` for the C8 deferral
- `…/00-authority/FIB-org-graph-governance-retrofit.md` → **§13** = "Deferred future capabilities (this retrofit's expansion gate)"

Oracles for the governance proof: `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 (ratified 2026-08-12, **observation-scoped** — it ratifies findings, never an authority site) + `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5.

**SGSL Lane 1 (PRD-095/EXEC-095) — its own chain, its own FIB (not entered through §16 or the retrofit's §13):**
```
0. FIB-software-governance-semantic-layer-AUTHORITATIVE   ROOT SCOPE (ratified 2026-08-17, corrected 2026-08-29; §13 own expansion gate)
1. ADR-066  SGSL programmatic-interface responsibility     the containment/judgment boundary (Accepted 2026-08-31)
2. PRD-095 -> EXEC-095-sgsl-e3-exemplar                     requirements -> execution (COMPLETE 2026-09-01)
3. Gate H9 (+ one re-ratification)                          human act ratifying the candidate semantic_mediation contract
4. PRD-095-PRECIS.md                                        milestone precis — start here for the arc's story
```
Exact paths:
- `docs/00-vision/agentic-loop/SGSL/00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md`
- `docs/80-adrs/ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md`
- `docs/10-prd/PRD-095-sgsl-e3-exemplar.md`, `docs/21-exec-spec/EXEC-095-sgsl-e3-exemplar.md`
- `docs/00-vision/agentic-loop/SGSL/90-status/PRD-095-PRECIS.md`
- `docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml` (Gate H9's ratified candidate contract)
- Not-authorizing follow-ons (do not treat as scope): `docs/00-vision/agentic-loop/SGSL/00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` (became EXEC-096's sole authority), `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md` (direction only)

**EXEC-096 — the assembler (directive-authored; no PRD, no FIB, no ADR):**
- Authority: `SGSL/00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` (+ its Addendum of 2026-08-31)
- Spec: `docs/21-exec-spec/EXEC-096-sgsl-post-lane1-assembler.md` (DEC-096-1..14)
- Status: `SGSL/90-status/EXEC-096-completion-review.md` (signed PASS), `EXEC-096-PRECIS.md`, `EXEC-096-baseline-hashes.sha`, `ASSEMBLER-EFFICACY-REVIEW.md`, `ASSEMBLER-VS-STATIC.md`

**Lane 2 coordination plane (PRD-096 / EXEC-097) — a directive against the SGSL FIB's §13 Lane 2 subsection (force order, from `delt-python-harness/references/AUTHORITY-CHAIN.md`, verified on disk 2026-09-15):**
```
0. FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE     ROOT SCOPE (ratified 2026-09-02; §A0 anchors to SGSL FIB §13; §15 human questions)
1. LANE-2-E3-PROOF-ORACLE                              WHAT "CORRECT" MEANS — FROZEN 2026-09-02, BEFORE the PRD; 12 predicates / 14 checks
2. ADR-067  Lane 2 coordination boundary               -A coordination authority · -B runtime & reopening · -C execution boundary · -D durable semantic identity
   + adr-067-amendments.md                             dispositions recorded upstream of the PRD
3. SEC-NOTE-LANE-2-CONTROL-PLANE                        threats T1–T8 / controls C1–C8; security_posture: conditionally_sound
4. PRD-096 -> EXEC-097                                  AC-1..AC-21; Appendix C = 17 fields / 22 authority assignments -> 16 workstreams, DEC-097-1..13, V-1..V-5 (COMPLETE 2026-09-05)
5. GATE-L2-H1 record · GATE_R6 determination            the two mid-build human acts
6. EXEC-097-PRECIS.md                                   milestone precis — start here for the arc's story
```
Exact paths:
- `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` (drafts `-001.md` / `-001-amended.md` retired to `archive/`)
- `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md`
- `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/GATE-L2-H1-RATIFICATION-RECORD.md`
- `docs/80-adrs/ADR-067-lane-2-coordination-boundary.md` (status Accepted, 2026-09-02, owner Human) — cite as `ADR-067-A §1.3`, never a bare section number
- `docs/30-security/SEC-NOTE-LANE-2-CONTROL-PLANE.md` — ⚠ its C1–C8 are unrelated to `SEC-NOTE-ORG-GRAPH-RETROFIT`'s C2/C5/C6/C8/C9; name the SEC note. Its gate section records `security_posture: conditionally_sound` (several controls are implementation obligations that became enforceable when ADR-067 froze), and EXEC-097's frontmatter cites that posture — but the note's own header status line still reads "Draft — awaiting `sec-approved`" (verified 2026-09-15). Read the posture from the gate section, not the header; the unstamped header is a documentary lag, not an open question
- `docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md` (`design_authority: agentic-harness-authority`; §6 records that no PT-2 domain skill governs this surface)
- `docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md` — ⚠ **PRD-096 pairs with EXEC-097, not EXEC-096**; the counters collided. Every workstream `executor: delt-python-harness`
- `docs/00-vision/agentic-loop/SGSL/LANE-2/30-reference/` — `adr-067-amendments.md`, `LANE-2-E3R6-DETERMINATION-AND-REEXAMINATION.md` (GATE_R6: fork/replay not load-bearing; selection survives on R3/R4/R5), `LANE-2-RUNTIME-PIN-RECORD.md` (claims verified against the pin are *warrant*; anything else *direction*), `LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` (§7 superseded by GATE_R6 for reopening), `LANE-2-ADK-RUNTIME-SELECTION.md` (superseded on technology direction; still the source of the E3-R1..R8 criteria), `LANE-2-SKILL-ROUTING-MATRIX.md` (ADOPTED 2026-09-03, binding), `agentic-harness-bespoke-skill-directive.md` (the directive that shaped `delt-python-harness`), `LANE-3-DIRECTION-PROVISIONAL.md` (direction, NOT authorization), `exec-097-audit.md`, `prd-096-audit.md`, `lane-2-refs.md`
- `docs/00-vision/agentic-loop/SGSL/LANE-2/90-status/` — `EXEC-097-PRECIS.md`, `LANE-2-E3-ORACLE-PROOF-RUN.md` (14/14), `LANE-2-E3-EFFICACY-REVIEW.md` (signed GRANTED 2026-09-05), `LANE-2-CONTROL-PLANE-EVIDENCE.md`, `PRD-096-baseline-hashes.md`/`.sha` (containment pre-image: `sgsl/*.py` + ratified schema), `PRD-096-requirements-pre.txt` + `PRD-096-approved-requirements-delta.txt` (the two-line delta), `POST-LANE-2-SEQUENCE-GUIDE.md`, `LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md`
- Checkpoint: `.claude/skills/build-pipeline/checkpoints/PRD-096.json` (`status: complete`; 150KB+ — read `resume_brief` only)
- Builder skill: `.claude/skills/delt-python-harness/` (+ `references/FIELD-AUTHORITY.md`, `ORACLE-CHECKS.md`, `LANGGRAPH-BOUNDARY.md`, `AUTHORITY-CHAIN.md`) — the mechanism-level authority this skill points to instead of duplicating

**Post-Lane-2 `e3` dual-swim-lane execution experiment (ACTIVE) — sub-arc, its own FIB:**
```
0. FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE   ROOT SCOPE (RATIFIED 2026-09-14, H-0; §8/§9/§23/§25 first)
   + FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST          emergent-architecture gate; harness behaviour as evidence class B
   + FIB-ADDENDUM-EXEC-SPEC-COMPRESSION-EXPERIMENT               must run BEFORE Lane 3 execution semantics freeze
1. E3-DUAL-SWIM-LANE-EXECUTION-PLAN (approved w/ amendments)     how it executes; §3 decisions D-1..D-9; §4 Phase 0 steps — STOP tuning it (ruled 2026-09-14)
2. E3-BASELINE-FREEZE (H-1) · E3-PRE-ADR-RECONNAISSANCE (H-1a)   the common problem definition (accepted 2026-09-15)
3. ADR-068 (H-2, HUMAN, PENDING) -> execution_intent.json -> E3-REMEDIATION-ORACLE (H-4, frozen BEFORE contract) -> E3-EXECUTION-CONTRACT (H-5) -> SEALED-DISPOSITIONS -> FREEZE_SHA
4. E3-EXPERIMENT-LEDGER                                          THE MAP — read first in any fresh coordinator session
```
Exact paths — all under `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/`:
- `README.md` (artifact index + reading order); `00-authority/` (FIB + 2 addenda, `E3-BASELINE-FREEZE.md`, `e3-sgsl-envelope-at-freeze.json`, `e3-lane2-pending-gate-at-freeze.json`, `E3-PRE-ADR-RECONNAISSANCE.md`; later `execution_intent.json`, `E3-REMEDIATION-ORACLE.md`, `E3-EXECUTION-CONTRACT.md`, `SEALED-DISPOSITIONS.md`); `20-plans-briefs/` (`E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md`, `amendments.md`, `FIB-D1-AMENDMENT-DRAFT.md` — §A applied, §B–§D pending human ruling); `90-status/` (`E3-EXPERIMENT-LEDGER.md`, `HARNESS-FIELD-FINDINGS.md` (HF-001…), `HF-002 — Governance Gate Density and Assurance-Ceremony Overhead.md`); `lanes/` (`_template/`, `A/`, `B/` — filled inside lane worktrees, merged back as evidence)
- Future ADR: `docs/80-adrs/ADR-068-…` (decision-only; not yet written — content is the human's H-2 decision; per `90-status/H-2-directive.md` it is drafted beforehand by `lead-architect` from `split-brain-authority`'s candidate analysis, unratified until H-2)
- Lane worktrees (NOT yet created; from FREEZE_SHA only): `trees/exp/e3-lane-a` (branch `exp/e3-lane-a-exec`, port offset 7), `trees/exp/e3-lane-b` (branch `exp/e3-lane-b-thin`, port offset 8)
- A LANE session reads only what the contract cites — never the README's Phase-0 mechanics, never the other lane's folder, never `trees/feat/org-graph`.

## Folder map — root `docs/00-vision/agentic-loop/agentic-harness/`

| Folder / file | Role |
|---|---|
| `00-authority/` | FIB, static/dynamic directive, constitution-drafting directive, **phase ledger** |
| `10-requirements/` | PRD-H (main), PRD-H-P2 (sidecar), **PRD-H-P4 (delivered — gate-passed)** |
| `20-plans-briefs/` | P3 traversal-engine plan (executed), **P4 steward-ruling brief** (executed; field→query wiring), `constitutional-change-path-direction.md` (mutation-path seed, §16) |
| `30-reference/` | ⚠ **NON-authoritative:** ARC (stale slugs/scope), RESEARCH (industry compass), the skill-creation brief |
| `40-deliverables/` | **SOURCE OF TRUTH** — see below |
| `90-status/` | PRECIS-0-3, phase-4 scaffold directive, ruling-shape reconciliation handoff, DA findings |

**`40-deliverables/` (source of truth):**
`D3LT-ORGANISM-CONSTITUTION-v0.md`, `D3LT-ORGANISM-GRAPH-v0.yaml` (now carries the `e3` `governance_binding`), `organism.schema.json` (amended for it), `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md`, **`STEWARD-RULING-SCHEMA-v0.yaml` (live, v0.1.0)**, `archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml` (the superseded contract the base-arc examples conform to), `candidate/` (WS2 pre-ratification staging), and three example rulings:

| `examples/…` | contract |
|---|---|
| `steward-ruling-loyalty-accrual-v0.yaml` | archived v0.0 — base-arc golden |
| `steward-ruling-loyalty-accrual-final-v0.yaml` | archived v0.0 — base-arc accepted ruling (`admit_with_containment`) |
| `steward-ruling-loyalty-accrual-governance-v0.yaml` | **live v0.1.0** — EXEC-094 governance ruling, route `ADR` |

## Other key pointers

- **Scaffold (intent frozen):** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
- **Tooling:** `tools/organism-graph/` —
  - base arc: `load_graph.py`, `queries.py` (**unchanged by EXEC-094** — DEC-094-4), `validate_graph.py`, `run_golden.py`, `golden_questions.yaml` (now 12 questions), `negative-test.yaml`, `steward_report.py` (mechanical-tier CLI, now emits the governance tier), `test_steward_report.py` (**7/7**)
  - EXEC-094: **`validate_governance.py`** (the C5 *named owner* of all governance validation — one rule, one owner), **`test_governance_binding.py`** (**8/8**), **`fixtures/`** (`state1/`, `state4/`, `negative/` — 5 negative fixtures each rejected for its *own* reason within `max_errors: 1`), **`check_constitutional_change_control.py`** (C8 state-as-found, re-runnable)
  - EXEC-095 (Lane 1): **`sgsl/`** — `contract.py` (typed request/response dataclasses; **zero `frozen=True`** — V-1), `service.py` (`query_governance`, `evaluate_seam`), `evidence.py` (`get_evidence`), `derivation.py` (`build_derivation_record`); **`test_sgsl_parity.py`** (**11/11** — AC-1,2,3,5,6,7,8,9 + 2 DA-closure assertions + schema-instance validation). Plain functions — no worker skill mediates them.
  - EXEC-096 (assembler): **`sgsl/assembler.py`** (`semantic_mediation` — the envelope's sole live constructor), **`load_semantic_mediation_schema.py`** (top-level schema-acquisition adapter, DEC-096-13 — `sgsl/*.py` does no filesystem I/O), **`test_sgsl_assembler.py`** (**10/10**)
  - EXEC-097 (Lane 2): **`lane2/`** — `contract.py` (`CaseState`, `ImmutableProjection`, `RouteAuthorization = HumanGateGranted`, `ExecutionIntent`/`ExecutionResult`/`InvalidationMark`/`PostBuildProof`, `CaseStatus` ×7, `EXEMPLAR_SEAM_ID`/`assert_exemplar_scope`, four currency lookups), `write_authority.py` (the 22 assignments as an import-time-enforced table), `semantic_boundary.py` (**the one `semantic_mediation` call site**), `eligibility.py`, `join.py`, `convergence.py`, `reopening.py`, `resume.py`, `post_build_proof.py`, `build_adapter.py`, `human_gate.py`, `cli.py` (`list-pending-gates` / `grant-gate` / `deny-gate`, stdlib argparse); **11 `test_lane2_*.py`** (`boundary, contract, convergence, eligibility, human_gate, join, oracle_proof, post_build_proof, reopening, resume, write_authority`) + **`verify_lane2_script_tests.py`** (O-2 AST guard, runs first) + **`verify_lane2_runtime_pin.py`** (7/7) + **`verify_requirements_delta.py`** + `_ws11_child.py`. `requirements.txt` pins `langgraph==1.2.11` and `langgraph-checkpoint-sqlite==3.1.1`. **Git-ignored, worktree-local:** `.venv/` (recreate in every worktree — see `tools/organism-graph/README`), `lane2/.cases/cases.sqlite` (the live case store), `lane2/.handoff/` (intent/result documents; proof-run residue archived to `.handoff/archive-proof-runs-20260905/`), `lane2/.cases/oracle-proof-20260905-build/`. Canonical runner: `./.venv/bin/python <module>.py`, one module at a time, exit code — never `python3 test_lane2_*.py`.
- **Governance status records:** `90-status/` — `C8-org-graph-change-control-verification.md`, `PRD-094-ratification-state-verification.md`, `PRD-094-reconciliation-record.md` (WS7 AC-5), `PRD-094-efficacy-review.md` (**WS8 terminal, signed**)
- **SGSL status records:** `docs/00-vision/agentic-loop/SGSL/90-status/` — `PRD-095-PRECIS.md` (milestone precis), `PRD-095-baseline-hashes.md`/`.sha` (WS0 containment baseline), `SEMANTIC-MEDIATION-SCHEMA-RATIFICATION-RECORD.md` (Gate H9 — note it lives under `00-authority/`), `EXEC-096-PRECIS.md`, `EXEC-096-completion-review.md`; Lane 2 records under `SGSL/LANE-2/90-status/` and the experiment's under `SGSL/E3-EXEC-EXPERIMENT/90-status/` (listed above)
- **Checkpoint numbering collision:** main's PRD-095 is *browser-iframe receipt printing* (PR #63), so `checkpoints/PRD-095.json` is the printing checkpoint and the SGSL one is `checkpoints/PRD-095-sgsl-e3-exemplar.json`. `docs/10-prd/PRD-095-*.md` and `docs/21-exec-spec/EXEC-095-*.md` each exist twice with different suffixes — read the suffix.
- **Proof oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Skill format:** `.claude/skills/agent-skill-spec.md`
- **Structural exemplars:** `.claude/skills/split-brain-authority/`, `.claude/skills/system-canon-propagation-authority/`

## Current arc state (2026-09-15 — verify against the phase ledger, the PRD-094/PRD-095/PRD-096 checkpoints, and the E3 experiment ledger)

**Base arc.** Phases 0–3 gate-passed 2026-07-07; engine live and read-only proven. **Phase 4 gate-passed 2026-07-09** on human terminal-proof acceptance (4/4 predicates vs `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`). Ruling shape frozen `09cf561f`; PRD-H-P4 at v0.3 (D1 = Option-A; DEC-BUILD-1 = `direct_graph_evidence` in comment form). Arc **ENDED**; FIB §16 opened. Committed `2104e834`.

**Governance retrofit (PRD-094 / EXEC-094).** The first — and so far only — program admitted through §16. **COMPLETE 2026-08-13**: 9 workstreams (WS0–WS8), 9 gates, four of them human acts (WS0 preconditions · WS3 contract re-freeze · WS7 artifact review · WS8 terminal efficacy). Committed `dfb37abb → 0fcabfde` on `feat/org-graph` (11 commits, +9,084). Checkpoint: `.claude/skills/build-pipeline/checkpoints/PRD-094.json` (`status: COMPLETE`).

Delivered: the `e3` `governance_binding`; contract re-frozen **v0.1.0** (20 → 31 required fields); `validate_governance.py` as the C5 named owner; five-state fixtures with 9 mutation probes proving every check bites; the governance ruling; ADR-064 + ADR-065 ratified.

Terminal outcome, deliberately: the fracture is left **undecided and honestly labeled** — `authority_status: contested`, `authoritative_site: null`, routed to a human, two competing sites recorded and neither ranked. Arc **ENDED**. Its own gate (`FIB-org-graph-governance-retrofit` §13) is not yet consumed; C8 stays deferred-on-record and configuring it is an anti-requirement.

**SGSL Lane 1 (PRD-095 / EXEC-095).** The first — and so far only — program under the SGSL FIB (its own root scope, not entered through §16 or the retrofit's §13). **COMPLETE 2026-09-01**: WS0–WS8 + Gate H9 (ratified, then re-ratified once) + WS_EFFICACY — 11 gates total, four human acts (WS0 baseline, Gate H9 ratification, Gate H9 re-ratification, WS_EFFICACY acceptance). Committed `4447ea1d` on `feat/sgsl-e3-exemplar` (17 files, +4,884/−27), preceded by the design/planning-only intake commit `16499d49`. Checkpoint: `.claude/skills/build-pipeline/checkpoints/PRD-095-sgsl-e3-exemplar.json`.

Delivered: `tools/organism-graph/sgsl/` (`query_governance`, `evaluate_seam`, `get_evidence`); the ADR-066 judgment boundary; the `semantic_mediation`/`SemanticMediationResult` contract, ratified at Gate H9 and — at the close of Lane 1 — deliberately left without a live constructor. Terminal outcome: the same `e3` facts the base arc and EXEC-094 already proved are now reachable as typed, callable operations, and `evaluate_seam` structurally cannot select a route even by accident. Arc **ENDED**.

**EXEC-096 — post-Lane-1 semantic mediation assembler (directive-authored; no PRD, no FIB, no new ADR).** Closed **2026-09-02**; build `62bfaf22`, closure `55fbcdc8`. Sole authority: `00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md` (plus its Addendum of 2026-08-31 defining semantic parity as parity over live-derivable facts). Delivered three files — `sgsl/assembler.py` (`semantic_mediation`, the envelope's sole live constructor), `load_semantic_mediation_schema.py` (schema acquisition adapter, DEC-096-13), `test_sgsl_assembler.py` (10/10) — with zero edits to any of the thirteen containment-hashed files. Governing artifacts: `SGSL/90-status/EXEC-096-completion-review.md` (signed PASS) and `EXEC-096-PRECIS.md`; spec at `docs/21-exec-spec/EXEC-096-sgsl-post-lane1-assembler.md` (14 decisions, DEC-096-1..14).

Its own gate (`FIB-software-governance-semantic-layer-AUTHORITATIVE` §13, gating Lane 2/Lane 3): EXEC-096 closed Lane 2's named prerequisite, and **the Lane 2 subsection was subsequently OPENED 2026-09-02** by ratification of `SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` — one bounded `e3` exemplar only. Four items were carried forward on the record, unresolved by closure: the ratified schema's `$id` still reads `...candidate` (DEC-096-14); the directive's Addendum retains a false evidentiary sentence ("the ONLY fields that differ" — six actually differ; the ruling is unaffected and the correction lives in DEC-096-6's third revision); efficacy evidence is confirmation-only and self-authored, with no human acceptance gate of the kind WS_EFFICACY provided; and the envelope carries no content digests — **ruled for v0 by ADR-067-D §4.5** as a freshness obligation on Lane 2 (re-run `semantic_mediation(...)` before governance-dependent progression; no new Lane 1 field; Lane 2 may not mint digests locally). Note the *other* commonly-repeated "gap" — the regulation scalars and hazard context — **is not real**: all six are `required` schema fields, populated and passed through verbatim (verified 2026-09-02).

**Lane 2 coordination plane (PRD-096 / EXEC-097).** The first — and only — program admitted through the SGSL FIB's §13 Lane 2 subsection. Design pipeline `83f8efba → a4e936c9` (Phases 0–4) → PRD-096 approved `bb2b42bb` (2026-09-02) → EXEC-097 spec `4c46134c` (2026-09-03) → build `8657a079 … bae6186b` (WS1/WS11 → WS12) → **WS_EFFICACY signed GRANTED 2026-09-05** (`c2243c06`; follow-up `5489c11e` deleted a dead accessor, P11a-ii 125 → 124 defined constructs) → précis `6fe17182`. 17 commits, 30 files, 11,447 insertions under `tools/organism-graph/`, **0 lines changed under `sgsl/`** (containment diffable, not asserted). 16 workstreams: WS0_BASELINE, WS11 (runtime pin), **GATE_L2_H1** (human — HG-1..HG-4 ratified individually as leaves), **GATE_R6** (human, blocking — fork/replay not load-bearing; ADR-067-B §2.8 fired; selection survived on R3/R4/R5 + narrowness), WS1–WS10, WS12 (oracle proof run, 14/14, 3/3 non-discretionary), **WS_EFFICACY** (human). Three Phase-10 human rulings R10-1..R10-3 fixed the authoritative reading for the proof. Checkpoint `.claude/skills/build-pipeline/checkpoints/PRD-096.json` (`complete`).

Delivered: `tools/organism-graph/lane2/` (12 modules, 4,425 LOC) + 11 script-runner tests and 3 verifiers (6,973 LOC); `CaseState` sealed with 22 write-path-enforced authority assignments; one `semantic_mediation` call site; a human gate as a store fact with a CLI pair; kill-and-resume durability proven by SIGKILL; freshness on every governance-dependent act; contradiction-preserving join; obligations-based convergence; a handoff-document build seam the real `/build` consumed; post-build proof and selective non-destructive reopening. Terminal outcome: **one governed `e3` case carried across processes and a human's absence, closed only when governance said so — and still structurally unable to decide anything.** Standing gates at closure all exit 0 (O-2 guard · 11/11 modules · requirements-delta · runtime-pin 7/7 · containment · sgsl-regression ×5 under system `python3` · EXEC-097 validator PASS). Arc **ENDED — STOP HERE** (the human's verbatim disposition). Carried, not fixed: loader-path-injected moved basis; concurrency unexercised; evidence-vanished shape unstaged; locale-dependent `git hash-object` glob; dangling `D-R8`; one-machine proof stores.

**Post-Lane-2 `e3` dual-swim-lane execution experiment — ACTIVE.** FIB + two addenda **ratified 2026-09-14 (H-0)** (`b0c1cb48`); **H-1** (baseline freeze) and **H-1a** (pre-ADR reconnaissance) accepted 2026-09-15 (`f5a4be73`). A **real Lane 2 case** `case-e3-2026-09-15T01:36:27+00:00` is open at `suspended_for_human_gate` in the coordinator worktree's store (one contradiction mark; routes `[ADR, investigation]`; graph `0.1.0`, sidecar sha `d0af404f…`). **BLOCKED on H-2, the human's ADR-068 decision.** Nothing is frozen; no lane worktrees exist; Lane A/B, the remediation oracle, the execution contract, sealed dispositions, and FREEZE_SHA all follow H-2. HF-001 and HF-002 are recorded pre-bifurcation. Plan tuning is stopped by ruling. The experiment's Phase 4 is where the graph delta `0.1.0 → 0.2.0`, the Lane 2 case's proof/close, the Lane 3 shape ruling, and the broader Loyalty ADR disposition review all land.

**Branch state (2026-09-15).** `feat/org-graph` is pushed to `origin/feat/org-graph` at `e755823d` (main merged **in**, PRD-095 collision kept as-is by ruling); HEAD `f5a4be73` local. **No PR, no merge to `main` — by user decision**: the branch is harness prototype work and the next workstreams branch off it. Pre-commit prettier rewrites committed JSON, so record hashes *after* commit. The prevent-destructive Bash hook false-positives on `-f`…`main` fragments — keep `git push` and `gh` calls in separate plain commands.

**Five programs have ENDED; one experiment is ACTIVE.** `FIB-org-graph-governance-retrofit` §13 remains live and unconsumed. `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 is **split**: its Lane 2 subsection was opened 2026-09-02 and **consumed** by EXEC-097 (closed 2026-09-05); its Lane 3 subsection is still shut and `LANE-3-DIRECTION-PROVISIONAL.md` is direction, not authorization. Name the FIB — and the lane — whenever citing "§13"; name the SEC note whenever citing a control number.
