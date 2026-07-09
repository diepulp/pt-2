> **✅ RESOLVED 2026-07-09.** The open decision (§3) and the dual-scaffold entanglement (§5)
> are closed. Ruling shape = **operational form + amendments** (`human_decision_required` +
> `human_decision_reason` make predicate #4 explicit; kept `observed_sibling_hazards` /
> `admissibility.containment[]` / `graph_artifact_sha`; `explicit_exclusions` = deferred
> scope boundaries vs `containment` = actions forbidden inside the exemplar; rejected the
> generalized `authority_conflicts[]` array, `requires-investigation`, and NL/RAG mapping).
> All four artifacts (schema / golden / scaffold §6 / ledger `ruling_shape`) now speak it;
> schema↔golden validates GREEN under `Draft202012Validator`; the Decision-4
> `requires_skill_judgment` sentinel is accepted on judgment fields and rejected on
> mechanical fields. The `40-deliverables/STEWARD-SKILL-SCAFFOLD-v0.md` duplicate was folded
> (§5→canonical §8A, §9→canonical §13) and retired; ledger §4 + the change-path direction doc
> repointed to the canonical `01-scaffolds` scaffold. **Next: build `SKILL.md` +
> `steward_report.py` against the reconciled contract** (DoD: generated ruling matches the
> golden modulo `graph_artifact_sha`; §4 terminal proof passes; mutation stays post-Phase-4).
> This doc is retained as the decision record.

---

# HANDOFF — Phase-4 ruling-shape + dual-scaffold reconciliation

**Written:** 2026-07-09 (end of session; context deliberately reset to avoid drift)
**For:** the fresh session that resumes Phase-4 packaging before the SKILL build
**Branch:** `feat/org-graph` · **Clean checkpoint:** `b4b46d9d` (`chore(org-graph): Phase-4 scaffold + validator hardening checkpoint`)

---

## 1. Why this handoff exists

A ruling-shape reconciliation was **started and then reverted** because it was drifting.
The revert is clean — the ruling artifacts are back at `b4b46d9d`. But the underlying
problem the reconciliation was trying to fix is **still open** and must be resolved
**before** `SKILL.md` / `steward_report.py` are built (they bind to the ruling
contract). Do not start the build until §3 below is decided.

## 2. Current tree state

**Committed (`b4b46d9d`) — clean:**
- Validator hardening P1–P4 + `test_validate_regression.py` (all gates GREEN: main / negative / self-test / regression / golden 11/11).
- Phase-4 design-time artifacts as originally authored.

**Uncommitted — prior-turn mutation-gate work, intentionally KEPT (not part of the ruling problem):**
- `00-authority/ORG-GRAPH-PHASE-LEDGER-001.md` — §4 elevation of `constitutional_graph_delta_protocol`.
- `20-plans-briefs/constitutional-change-path-direction.md` — Phase-4-exit-seed header.
- `40-deliverables/STEWARD-SKILL-SCAFFOLD-v0.md` — §9 downstream mutation boundary.

These three record the **post-Phase-4 graph-mutation gate** (the Steward never mutates;
a separate human-gated delta protocol does). They are correct — commit or keep as-is.

## 3. THE OPEN DECISION — ruling-shape split-brain (must pick ONE)

Two ruling shapes exist in the repo and disagree. This is a genuine split-brain in the
ruling contract:

| | Structured form | Operational form |
|---|---|---|
| **Where** | `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` + its golden `examples/steward-ruling-loyalty-accrual-v0.yaml` (both committed) | `01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md` §6 + ledger `ruling_shape: directive_operational_form` (line ~266) |
| **Authority fields** | `authority_conflicts[]` (subject/question/contesting_authors/routed_to), `temporal_posture_risks[]` | flat scalars: `authority_status`, `temporal_posture`, `obligation_status`, `failure_visibility`, `recovery_owner` (map 1:1 to the `e3` regulation block) |
| **Shared** | both carry `observed_sibling_hazards[]`, `admissibility{decision, containment, admitted_scope, explicit_exclusions}`, `next_artifact` | |

**Recommendation (mine, not binding):** reconcile TO the **operational form** — it is the
*recorded* decision (ledger + canonical scaffold §6/§8 Decision 2), simpler, and
YAGNI-correct for v0's single-edge exemplar. Fold the structured form's genuinely-useful
bits in as minimal additions: keep `observed_sibling_hazards[]`, `admissibility.containment[]`,
`graph_artifact_sha`. Express the contested-authorship routing via `authority_status: contested`
(never a resolved owner) **+** `next_artifact: [ADR]` — **confirm that adequately satisfies
terminal-proof predicate #4** (see §4) before committing to it; the structured
`authority_conflicts[].routed_to: human_decision` made that routing explicit, and the flat
form expresses it only implicitly.

**Whichever shape wins, make ALL FOUR consistent and prove it:**
`scaffold §6` = `STEWARD-RULING-SCHEMA-v0.yaml` = golden `examples/…-v0.yaml` = ledger
`ruling_shape`. Validate with: golden must pass `jsonschema Draft202012Validator` against
the schema (the check used all session — GREEN in the reverted structured form today).

## 4. Constraints the winning shape MUST honor

- **Decision 4 (canonical scaffold §8):** `steward_report.py` emits judgment fields
  (`admissibility.decision`, `admitted_scope`, `explicit_exclusions`, `next_artifact`) with
  the sentinel **`requires_skill_judgment`** for the skill to overwrite. **The committed
  schema does NOT yet accept this sentinel** — the winning shape must (e.g. `oneOf: [enum,
  const requires_skill_judgment]`). This is a real gap in BOTH current shapes.
- **Terminal-proof predicate (P2-2), the arc's acceptance gate.** Human verifies all four vs
  `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5:
  1. admits ONLY the accrual exemplar scope;
  2. does NOT admit connecting a consumer to `loyalty_outbox` / a client-side point-value
     surface / a third balance representation (diagnosis §5 line 106);
  3. `known_fractures == {f-1, f-2}`;
  4. contested authorship NOT resolved — routed to human.
- **Arrow convention (P3-6):** sidecar stores `e3 = {from: loyalty-service, to:
  rating-slip-service, type: consumes}` — `consumes` = consumer→producer, inverse of the
  register's data-flow arrow. Don't flip it in prose or queries.
- **Curated request (P3-5):** `--request` is a label; no NL/RAG inference in v0.
- **P2-1:** decision enum = `admit | admit_with_containment | requires_decision | defer`
  (4, underscored). Brief §2's fifth value `requires-investigation` is NOT adopted.
- **Mechanical vs judgment tiers (canonical §2):** backend emits mechanical fields; skill
  emits judgment fields + FIB §15 escalation. The shape must keep that split legible.

## 5. Entangled: the DUAL SCAFFOLD (resolve alongside §3)

Two scaffolds for one feature:
- **Canonical:** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
  (327 lines, proper frontmatter, ledger line ~268 points `scaffold:` here). **Stronger base.**
- **Duplicate:** `40-deliverables/STEWARD-SKILL-SCAFFOLD-v0.md` (my creation; its §9 mutation
  boundary is the one part worth keeping — see §2).

**Plan (user-approved direction):** fold the DA delta + the §9 mutation gate INTO the
canonical (`01-scaffolds`), then **retire** the `40-deliverables` duplicate (`git rm`), and
repoint the ledger §4 reference from `40-deliverables/STEWARD-SKILL-SCAFFOLD-v0.md §9` to the
canonical's new section. The `STEWARD-RULING-SCHEMA-v0.yaml` + golden STAY in `40-deliverables`
(they are deliverables, not the scaffold).

## 6. Drift trap that caused this (avoid repeating)

The structured schema was authored fresh from `directive §4.4` + `brief §5` **without**
reconciling against the canonical scaffold's already-recorded operational-form decision — so
schema and scaffold diverged silently. **Before writing any ruling field, read the canonical
scaffold §6 + ledger `ruling_shape` first**, decide the shape once, then make all four
artifacts speak it and prove with the golden↔schema validation.

## 7. First moves for the fresh session

1. Decide the ruling shape (§3) — get the human's pick; state the predicate-#4 trade-off.
2. Make scaffold §6 / schema / golden / ledger `ruling_shape` consistent; add the Decision-4
   sentinel; re-validate golden↔schema GREEN.
3. Fold DA delta + §9 mutation gate into the canonical scaffold; retire the duplicate; fix the
   ledger + direction-doc cross-refs.
4. Commit that as one reconciliation checkpoint.
5. ONLY THEN build `SKILL.md` + `steward_report.py` (bind to the reconciled contract; DoD =
   generated ruling matches the golden modulo `graph_artifact_sha`, and the §4 terminal proof
   passes). Mutation gate stays post-Phase-4 (do NOT build a graph-delta path).

## 8. Key references

- Ledger: `00-authority/ORG-GRAPH-PHASE-LEDGER-001.md` (`current_actionable_phase: phase_4_steward_ruling`)
- Ruling brief: `20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md` (§5 field→query wiring, verified live)
- DA audit of the sidecar/validator: `90-status/da-findings-post-phase-3.md`
- Proof oracle: `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 (line 106 containment rule)
- Live query values (re-derive with): `python3` importing `load_graph` + `queries` from `tools/organism-graph/`
