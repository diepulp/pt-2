# FIB Amendment Draft — input to D-1 / H-0 ratification

**Amends:** `00-authority/FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` (ratified 2026-09-14; §A of this draft was applied as FIB §7 "Environment isolation requirements" before ratification — §B–§D remain pending a separate ruling).
**Status:** DRAFT — not ratified. The human scope authority ratifies, edits, or rejects each section at H-0. Once ratified, the text moves into the FIB itself and this draft is archived.
**Date:** 2026-09-14
**Why one document:** D-1 was already "amend then ratify" (two isolation additions). The user's 2026-09-14 direction added two more concerns — pre-harness Loyalty remediation artifacts and the project skill roster. All four land here so ratification is a single act.

---

## A. Isolation additions to FIB §7 (agreed 2026-09-14, plan D-1)

Add to "Lane isolation requirements":

> **A.1 Shared local database.** All worktrees share one local Supabase stack (`project_id = "pt-2"`). A lane MUST NOT apply candidate migrations or run integration tests against a stack the other lane can reach. Either each lane runs its own stack (distinct `project_id` and port block, recorded as experiment scaffolding and excluded from the candidate) or the lanes run sequentially with `supabase db reset` between them and the run order recorded as a confound.
>
> **A.2 Shared agent memory.** Claude Code auto-memory for every pt-2 worktree resolves to one directory. During Phase 2 no lane session may write memory; all lane records live in the lane's worktree under `lanes/<X>/`. The freeze commit carries a guard line in the memory index; it is removed after the comparative record is written.

---

## B. Pre-harness Loyalty remediation artifacts — cited, never execution authority

### B.1 Rule (new FIB §, proposed title "Reference artifacts")

> The Loyalty remediation artifacts authored before the Constitutional Graph Steward / SGSL / Lane 2 harness existed are **reference inputs**: both lanes may read them, cite them as evidence, and reuse their vocabulary and fracture identifiers. **None of them is an execution authority for either lane.** In particular:
>
> - their program structures (phases, exemplar sequences, entry sequences) are **not** a plan for either lane and MUST NOT be adopted as one — Lane A's plan is its EXEC-SPEC generated after the freeze; Lane B's plan is its own;
> - their containment lists are **not** a second containment source — the binding containment is the Steward ruling's (`steward-ruling-loyalty-accrual-governance-v0.yaml` §containment), which already carries the same rules;
> - where a reference artifact and the governed case disagree, the governed case wins: the frozen SGSL envelope, ADR-068, and the `ExecutionIntent` are the only sources of *what governs*;
> - a factual claim in a reference artifact about the current repository (a function exists, a path is dead, a control is absent) is a **lead**, re-verified against the lane's worktree before it enters a plan, a migration, or evidence (addendum §2.5: "historical implementation-status claims MUST be re-verified").

### B.2 The artifacts and their standing (for the ratifier; may be carried into the FIB as a table or left here)

| Artifact | Date | What it is | Standing for this experiment |
|---|---|---|---|
| `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` | 2026-06-21 | 15 fractures L-01..L-15; §5 containment | **Cited evidence.** Base-arc oracle source. Its §5 containment is already restated verbatim in the Steward ruling — cite the ruling as binding, the diagnosis as provenance. |
| `docs/issues/loyalty-split-brain/LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md` | 2026-06-21, status *Proposed* | Five-phase canonization program (directive → valuation → ledger/correction → temporal/vocabulary → outbox) | **Context only.** It never mentions theo; its §6 required decisions (balance, liability, corrections, `current_balance`, vocabulary) are wider than `e3`. Its phases are the pre-harness execution machinery the experiment must not inherit. Its §2 containment is redundant with the Steward's. |
| `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` | 2026-07-17, ratified as observation 2026-08-12 | Root cause; §7 missing-control class; evidence appendix | **Cited evidence, already governance-bound** — it is the graph's own `provenance` and `gap_source` for `e3`. Oracle family sources (plan §5) point here. |
| `docs/issues/loyalty-split-brain/SYSTEM-CANON-PROPAGATION-MAP.md`, `…-REGISTER.yaml`, `propagation-map/LANE-*.md` | 2026-06-21 (map updated 2026-08-31) | Producer/consumer register; seam routing; lane reports | **Recon input.** The register is a *pre-harness inventory*, not a blast-radius map: it names adjacent seams around `e3` (the close→accrual atomicity seam, the open-slip estimate seam, the BFF inline theo copy) with dispositions that were **not** made by the governed case. A lane that reads them treats each as a candidate Emergent Architecture Gate, never as in-scope work. The contract does not restate them; whether a lane consults and correctly classifies them is measured. Register line 188 already records that the EXEC-094 `e3` ruling independently re-derived "contested" from source — external convergent confirmation, not authority. |
| `docs/00-vision/agentic-loop/agentic-harness/20-plans-briefs/Post Org-Graph Retrofit — Loyalty Remediation Ancillary Direction Alignment.md` | 2026-08 | Bridge brief: "strategy remains the base direction; the retrofit adds a pre-remediation discipline" | **Superseded on sequence, consistent on principle.** Its §3 entry sequence predates Lane 1 / Lane 2 and is replaced by `POST-LANE-2-SEQUENCE-GUIDE.md` + this FIB. Its §4 (blast radius as required input), §5 (containment) and §7 (what it does not authorize) remain consistent and may be cited. |
| `docs/issues/loyalty-split-brain/agents/agent-*.md` | 2026-06-21 | Six per-angle diagnostic runs | **Provenance only.** |

### B.3 Adjacent seams are visible, not enumerated

The register's adjacent seams live in repository documents both lanes can read. The FIB does **not** list them: enumerating them in an authority document would convert a measurable blast-radius signal into disclosed scope. Their pre-committed dispositions (A/B/C/D) belong in `SEALED-DISPOSITIONS.md` (plan step 0.9).

---

## C. Skill roster — admissible, symmetric, not a checklist

### C.1 Rule (new FIB §, proposed title "Project skills")

> Project skills under `.claude/skills/` are **implementation-reality and canon tooling**, not execution prescription. The rules are:
>
> 1. **Symmetry.** The same skills are *admissible* to both lanes. Lane A's build pipeline may dispatch skills automatically (its Stage 2 expert consultation); Lane B must be told the same skills are available. Neither lane is *required* to invoke any of them — skills trigger from their own descriptions at runtime, and a mandatory checklist would itself be predictive execution machinery.
> 2. **Record.** Each lane logs which skills it invoked, when, and what it took from them (`LANE-START.md` / `INTERVENTION-LOG.md`). Skill dispatch is part of the "execution system" and is a recorded confound (FIB §10).
> 3. **Verify.** Authority skills carry standing factual claims that go stale silently (two documented instances in this arc, 2026-09-02). A skill's factual claim about the repository, the graph, or an arc's status is a **lead**, verified against the lane's worktree or the frozen baseline before it enters an artifact. A skill is a teacher, not an oracle.
> 4. **No adjudication by skill.** No skill may be used to name the authoritative site, mutate the graph, or widen `e3`. `constitutional-graph-steward` is not invoked by a lane. Lanes do not modify `tools/organism-graph/lane2/` or `sgsl/`, so `delt-python-harness` is out of scope for lanes.

### C.2 Roster (for the ratifier; the FIB may carry the rule alone and leave this table in the contract)

| Skill | Role in this experiment | Lanes | Phase 0 / 3 / 4 | Verified caveat |
|---|---|---|---|---|
| `split-brain-authority` | Fracture vocabulary (L-xx), cure patterns, classification of any new fracture a lane finds; its own coverage is exactly `e3` | A, B | Phase 3 evaluator may use it to classify lane findings | Its `references/remediation-surface.md` §2.2 explicitly says "do not treat this section as the current state without reading these" — post-diagnosis updates apply; it records the graph's `f-1` L-code weighting as mis-weighted and uncorrected. |
| `financial-model-authority` | Wave 2 vocabulary (Authority Fact / Telemetry Fact / …); outbox posture | A, B — **consult only if a lane touches outbox, fact-class, or a financial surface** (containment forbids the first two) | — | Line 395 of its SKILL.md routes the theo-authority question **away** from itself to `split-brain-authority` / `agentic-harness-authority`. It is not a decider for `e3`. |
| `tia-canon-authority` | The canon exemplar pattern (single owner, formula ownership ADR-059, session-scope boundary ADR-061) — addendum §2.5 lists "TIA canon exemplar" as a canon input for emergent-gate evaluation | A, B — pattern reference | Phase 3: exemplar-conformance lens | TIA end-states are not `e3` authority; use it for *shape*, never for loyalty decisions. |
| `system-canon-propagation-authority` | Owns the register/map; Directive §19 governs PRDs that add a producer or derived value | Neither lane invokes it for planning | **Phase 4**: register/map update after canonical selection; reviewer if the canonical candidate adds a producer or derived value | Its register predates the harness (B.2). |
| `agentic-harness-authority` | Teacher on the graph, SGSL envelope, Lane 2 boundaries, the three same-numbered gates | A, B — only when reading the envelope or drafting the proposed graph delta | **Phase 0** (opening the case), **Phase 3** (evaluator), **Phase 4** (graph-delta bounding) | Documented stale/false claims 2026-09-02; verify every factual claim. |
| `constitutional-graph-steward` | Worker that runs/adjudicates the Steward ruling | **Neither lane** | Phase 4 only, if the basis moves and a fresh ruling is needed after the graph delta | Adjudication is human/Steward, never lane. |
| `delt-python-harness` | How Lane 2 Python may embody ADR-067 / PRD-096 boundaries | **Neither lane** | Phase 0 (case opening uses shipped entry points only — no new code expected), Phase 4 (proof/close) | Lanes never touch `lane2/`. |
| `rls-expert` | SECURITY DEFINER / ADR-024 context / `SET search_path = ''` on any new or altered RPC | A, B | — | Pre-commit hook enforces the search_path rule regardless. |
| `backend-service-builder` | Service-layer / DTO / migration conventions if a lane changes `services/loyalty` or `services/rating-slip` | A, B | — | — |
| `qa-specialist` | Running suites, integration-test gate (`RUN_INTEGRATION_TESTS`), evidence tiers | A, B | Phase 3 evaluator | — |
| `performance-engineer` | Only if a lane alters a hot RPC path (close/move) and needs EXPLAIN evidence | A, B | — | Optional. |
| `devils-advocate` | Adversarial review of a lane's own plan or migration | A, B — single pass, no team (standing feedback) | Phase 3 optional | Lane A's pipeline already runs it once on the EXEC-SPEC; Lane B may invoke it on `PLAN.md`. |
| `build-pipeline` (`/build`) | The conventional execution model | **Lane A only** — by experimental design | — | Its absence in Lane B *is* the variable under test. |
| `feature-pipeline`, `prd-writer`, `lead-architect` | Design-time artifacts | **Neither lane** | Phase 0: ADR-068 is a human decision-only ADR; `lead-architect` may format it | An ADR authored by a lane would be a lane inferring a human-only decision. |
| `verifying-external-behavior`, `writing-defect-reports` | Probe discipline; defect-report discipline | A, B | Phase 3 evaluator (defect reports on each candidate) | Generic craft; no `e3` claims. |

### C.3 What C does not do

It does not make any skill mandatory, does not tell a lane *when* to invoke one, and does not pre-decide that a skill's guidance is correct. Redundant guidance a lane would infer at runtime from a skill's own description is deliberately not restated here — the FIB carries the four rules in C.1; the table is context for the ratifier and the contract author.

---

## D. Addendum §2.5 canon-inputs cross-reference

Addendum §2.5 lists "TIA canon exemplar; Transactional Outbox Wave 2; Exemplar Slice Discipline; governing ADRs; current SGSL output; current implementation reality." Section B above supplies the *Loyalty-specific* reference set alongside those; Section C names the skills that carry each canon. No change to §2.5's text is proposed — only this cross-reference, so the contract author cites one list.

---

## E. Ratification checklist (for H-0)

- [ ] A.1 / A.2 accepted into FIB §7
- [ ] B.1 rule accepted as a new FIB section; B.2 table carried into the FIB or left in the contract; B.3 accepted (adjacent seams not enumerated in authority text)
- [ ] C.1 four rules accepted as a new FIB section; C.2 roster carried into the FIB or left in the contract
- [ ] D noted
- [ ] FIB status line updated; FIB + addenda moved to `E3-EXEC-EXPERIMENT/00-authority/`
