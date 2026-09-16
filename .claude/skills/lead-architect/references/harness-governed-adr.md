# Harness-Governed Decisions — Lead Architect in Tandem with the Org-Graph Harness

Read this when an architecture decision lands on a seam the org-graph harness governs. Today that is exactly one seam: `e3` (RatingSlip → Loyalty, meaning `meaning-accrual-basis`, authority scope `loyalty-accrual-theo-basis`), and the live artifact is **ADR-068**, the theo owner for the `e3` execution experiment. `assert_exemplar_scope()` refuses every other edge at runtime, so do not assume the harness covers any other domain.

**Contents:** §1 Relationship model · §2 Read / call / never-touch · §3 Vocabulary · §4 Decision-only ADR mode · §5 Definition of Done override · §6 Traps · §7 Routing · §8 Sources

---

## 1. Relationship model — tandem, consume-first (not linked)

The harness has four layers, and none of them decides. Each one is built so it *cannot* hold a decision:

| Layer | Produces | Can it decide? |
|---|---|---|
| `steward_report.py` + `constitutional-graph-steward` skill | a **verdict**: admissibility, containment, a selected SDLC *route* (`ADR`) | picks a *route* only; never an authority site |
| `tools/organism-graph/sgsl/` → `semantic_mediation()` | a **briefing**: governed facts, typed | no, by construction (ADR-066) |
| `tools/organism-graph/lane2/` | a durable **case** suspended at a human gate | no; only a human `grant-gate` chooses a route (ADR-067-A) |
| a **human** at a named gate (H-2 for ADR-068) | the authority decision | yes, and only here |

The Lead Architect sits *beside* this stack, not inside it. It **consumes** the harness's frozen artifacts and the domain skills' analyses, **drafts** the decision document, and may **recommend** a disposition. It does not call harness tools to generate design input, and it never performs a harness act.

Why not linked: the harness's value is that its facts are frozen, digest-pinned, and reproducible. A second live reader creates a second source that can disagree with the record the human signed (the frozen envelope at H-1). Consuming the frozen artifact keeps one source of truth; the only live calls worth making are read-only tripwires that prove nothing moved.

## 2. Read / call / never-touch

| Surface | Lead Architect may |
|---|---|
| Frozen SGSL envelope `SGSL/E3-EXEC-EXPERIMENT/00-authority/e3-sgsl-envelope-at-freeze.json` | **Read and cite.** This is the citable briefing, not a live call |
| Steward governance ruling `agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml` | **Read and cite** (route `ADR`, containment rules, `authoritative_site: null`). Do not ask for a fresh ruling: on an unchanged graph it reproduces the same facts |
| `E3-PRE-ADR-RECONNAISSANCE.md`, `E3-BASELINE-FREEZE.md`, `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7, ADR-039, ADR-019, ADR-065/066/067 | **Read and cite** |
| `split-brain-authority` candidate analysis (engagement step 7) | **Consume** as the option set. It describes candidates and never picks one; the recommendation is yours to make and label |
| `python3 tools/organism-graph/validate_governance.py` | **Run read-only after writing the ADR** as a tripwire. Expect `GREEN: 0 error(s), 0 human trigger(s), 9 standing review obligation(s)` |
| `tools/organism-graph/.venv/bin/python -m lane2.cli list-pending-gates` | **Read only**, to confirm the case is still `suspended_for_human_gate` |
| `sgsl.assembler.semantic_mediation(...)` | Only to confirm the live briefing still equals the frozen envelope. Never as fresh design input |
| `lane2.cli grant-gate` / `deny-gate`, `granted_by`, anything under `lane2/.cases/` or `lane2/.handoff/` | **Never.** The gate is a human act |
| The graph sidecar `D3LT-ORGANISM-GRAPH-v0.yaml`, its schema, `sgsl/`, `lane2/`, `queries.py`, `validate_governance.py` | **Never edit.** Graph changes happen in the experiment's Phase 4 through a human-ratified delta (`0.1.0 → 0.2.0`) |
| ADR-039's `status:` line | **Do not edit before Phase 4** (see §6, trap 1) |

## 3. Vocabulary (ADR-065 — use it in any artifact that feeds a harness gate)

- Say **ratified `authoritative_site`**, with its `authority_status` (`ratified` / `contested` / `provisional`) and its `authority_scope`. Do not say "canonical owner" or "canonical author". The harness keeps "canonical" for durable *semantic identity*, because real authority is often scoped, provisional, or superseded.
- `observation_status` and `authority_status` are independent. The RCA ratified *that* two competing theo sites exist (observation); it ratified nothing about *which* one holds authority. That second act is ADR-068.
- The violation to name is **"bypasses current ratified authority"**, not "non-canonical".
- The invariant a decision must keep: **at most one active ratified `authoritative_site` per `(meaning, authority_scope)`**. Different scopes (estimate vs settlement vs reporting) may legitimately have different sites.
- **Site labels are semantic identity, anchors are code (HF-001).** The graph labels the second competing site `mint_points_rpc`. No such function exists; its evidence anchor `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276` is the body of `public.rpc_accrue_on_close`. Cite the label with its anchor. Do not "correct" the label in the ADR and do not treat the naming drift as evidence for or against either site.

## 4. Decision-only ADR mode

Use this mode when a directive asks the Lead Architect to draft an ADR that a human ratifies at a named gate (for ADR-068: the H-2 directive, `SGSL/E3-EXEC-EXPERIMENT/90-status/H-2-directive.md`). The ADR records a decision and its consequences; everything about *how* belongs to the executors who come after the freeze.

**What you may do:** state the decision question, lay out the candidates (from `split-brain-authority`), recommend one, and explain the rationale. **What you may not do:** present the recommendation as decided. Until the human signs H-2, the ADR stays `status: Proposed` and every authority field stays unfilled.

Why the separation matters: the experiment compares two execution lanes that start from one identical, human-decided problem. If the draft reads as already decided, the human gate turns into a rubber stamp, and nobody can later tell whether the owner came from evidence or from whoever drafted first.

### Completeness check — the three triggers

The briefing fires `human_decision_required` on three triggers. A complete ADR-068 discharges each one, and nothing more:

| Trigger | The ADR must state |
|---|---|
| `contested_or_unratified_authority` | which site (existing or new) is the ratified `authoritative_site` for `loyalty-accrual-theo-basis` |
| `frozen_decision_conflict` | whether the decision **conforms to** or **supersedes** ADR-039 D3 (materialize `computed_theo_cents` at close). "Conforms" does not lift ADR-039 above `approved_conditional`: its Approval Condition 3 still requires SRM registration |
| `ownership_or_semantics_unestablished` | the **subordination rule**: every other accrual path consumes the owner's value and never recomputes it, stated generically without listing specific surfaces |

Also key each candidate to the envelope's invariant ids (`inv-one-theo-authority`, `inv-durable-close-to-accrual-obligation`, `inv-ledger-balance-conservation`) and say which `required_controls` it satisfies by construction. That keeps the analysis checkable against the envelope.

### Skeleton

```markdown
---
id: ADR-068
title: <decision title>
status: Proposed            # becomes Accepted only when the human signs H-2
date: YYYY-MM-DD
owner: Human (FIB §15 — authority for a meaning is a constitutional-identity decision)
decision_scope: >
  Seam-level only: the ratified authoritative_site for loyalty-accrual-theo-basis on e3,
  its subordination rule, and its relation to ADR-039 D3. Neither deprecates nor endorses
  the wider Loyalty architecture.
authority:                  # ADR-065 §2 fields — left empty until H-2
  meaning: meaning-accrual-basis
  authority_scope: loyalty-accrual-theo-basis
  authoritative_site: null
  authority_status: contested
  ratified_by: null
  effective_from: null
  superseded_by: null
evidence_basis: <frozen envelope path + sha256; steward ruling path; recon; RCA §5/§7>
---

# ADR-068: <title>

## Status
## Context            <!-- the contradiction, by label + anchor; the three triggers -->
## Decision Question  <!-- the three rows of the completeness check -->
## Candidates         <!-- per candidate: site, relation to D3, evidence by anchor, invariants
                           preserved, subordination rule, consequences, unresolved risks -->
## Recommendation     <!-- labelled a recommendation to the human, with rationale -->
## Decision           <!-- left blank until H-2; the human's words go here -->
## Consequences       <!-- architectural consequences only; no workstreams -->
## Deferred Obligations <!-- SRM/SRL binding, ADR-039 back-annotation, graph delta: Phase 4 -->
## Non-Goals          <!-- no implementation plan, no surface list, no widening past e3 -->
```

The `authority` block uses exactly the ADR-065 §2 fields, so the Phase 4 graph update can copy it across without translation.

## 5. Definition of Done override

For a harness-governed decision-only ADR, the default Definition of Done in `SKILL.md` changes:

| Default item | In this mode | Why |
|---|---|---|
| 2. Single recommended architecture | Becomes a **labelled recommendation**; the decision is the human's | ADR-065 firewall; the human gate must stay a real decision |
| 3. Core flows described | Only as far as the reconnaissance already discloses | More detail hands the lanes an execution plan and breaks the experiment's measured variable |
| 5. Canonical docs updated atomically | **Deferred.** No SRM or SRL edits before the freeze | Broader Loyalty canon convergence is ruled for the experiment's Phase 4 disposition review (ledger, 2026-09-15). Record it under Deferred Obligations |
| 8. Implementation plan actionable | **Removed.** The directive forbids an implementation plan | Planning is the lanes' work after FREEZE_SHA |
| 9. SRL extension record | **Deferred**, and recorded as an obligation. Assigning authority for a term is SRL §9.2 territory (ADR-backed semantic amendment) | Same Phase 4 disposition review |
| New: tripwires | `validate_governance.py` still GREEN `0/0/9` after the ADR is written; the case is still `suspended_for_human_gate` | Proves the draft disturbed no harness binding |

## 6. Traps

1. **Editing ADR-039's status breaks the governance validator.** `validate_governance.py` check C2.5 requires ADR-039's exact status string, `Approved (conditional — see Approval Conditions)`, to appear in `docs/80-adrs/ADR-039-measurement-layer.md`. Changing that line to "Superseded…" turns the binding RED in the middle of the experiment. If ADR-068 supersedes D3, record the supersession in ADR-068 only and list ADR-039's back-annotation under Deferred Obligations.
2. **The graph keeps saying `contested` after H-2.** It stays at `0.1.0` until the Phase 4 delta. That is expected. Do not read it as the decision failing to land, and do not edit the graph to match the ADR.
3. **A fresh Steward run is not new evidence.** On an unchanged graph it reproduces the recorded ruling. The Steward is barred from weighing owner candidates at all, so it cannot help with the decision either.
4. **Surfaces beyond the two graph sites are sealed.** Any specific disposition for another computation surface goes to `SEALED-DISPOSITIONS.md`, which the human writes. The ADR states the subordination rule generically.
5. **Lanes never author this ADR.** Two lanes could choose different owners, which would break the identical-problem invariant (FIB §12, §23).

## 7. Routing

| Need | Route to |
|---|---|
| What a harness term, layer, gate, or boundary means; whether something is in scope | `agentic-harness-authority` |
| The candidate set for a contested authority, with fracture anatomy and evidence | `split-brain-authority` (engagement step 7) |
| A verdict on a development request (route, admissibility, containment) | `constitutional-graph-steward`. Not needed for ADR-068: its recorded ruling already selected `ADR` |
| Granting the gate, naming the owner, ratifying the ADR | **a human** (H-2, then `grant-gate`) |
| Where the experiment stands | `SGSL/E3-EXEC-EXPERIMENT/90-status/E3-EXPERIMENT-LEDGER.md` (read its resume brief first) |

## 8. Sources

- `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md` — authority firewall, §2 field set
- `docs/80-adrs/ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md`, `docs/80-adrs/ADR-067-lane-2-coordination-boundary.md` — briefing and coordination boundaries
- `docs/80-adrs/ADR-039-measurement-layer.md` — D3 and Approval Condition 3
- `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/` — FIB, freeze record, reconnaissance, H-2 directive, ledger, harness field findings
- `tools/organism-graph/validate_governance.py` — C2.5 lifecycle check
- `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` §9.2 — ADR-backed semantic amendment
