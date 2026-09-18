# H-2 — Lead Architect Invocation Brief (ADR-068 draft)

**What this is:** the bounded, one-time brief passed to `/lead-architect` for the ADR-068 drafting step of the H-2 directive. It makes that single invocation harness-aware **without changing the skill**.
**Authority:** `../90-status/H-2-directive.md` (2026-09-15). Ledger step **0.4a**.
**Scope of this brief:** ADR-068 on seam `e3` only. It expires when H-2 is signed. It is not a standing rule for `lead-architect`.
**Why a brief and not a skill edit:** a permanent SGSL / Lead Architect integration is parked as a post-experiment harness improvement (HF-005). Editing a skill between H-2 and FREEZE_SHA would change tooling that belongs to the frozen baseline.

---

## 1. Your task

Draft **decision-only ADR-068**: the ratified `authoritative_site` for theo on the `e3` seam. You may recommend a disposition and explain it. **The decision is the human's, at H-2.** The ADR stays `status: Proposed` with its authority fields empty until then.

Input order: `split-brain-authority`'s candidate analysis (produced first by the same directive) → this brief → the evidence set in §3.

## 2. Overrides of `lead-architect` defaults (this invocation only)

The skill's defaults are written for ordinary architecture work, and several conflict with this pass. Where they conflict, this brief wins.

| Skill default | For ADR-068 | Why |
|---|---|---|
| Step 3 / DoD 2: "select recommended option" | Give a **labelled recommendation** to the human, not a decision | ADR-065 firewall; H-2 must stay a real decision |
| Step 1: query Memori, load the SRM, check `database.types.ts` | Use only the evidence set in §3 | The problem definition is frozen at H-1 / H-1a. New discovery beyond the reconnaissance hands the lanes information they are meant to find themselves |
| Step 5 / DoD 5: update canonical docs atomically (SRM) | **No SRM edits.** Record them as a deferred obligation | Wider Loyalty canon convergence is ruled for the Phase 4 disposition review (ledger, 2026-09-15) |
| DoD 9 / SRL admission: create an SRL record | **Deferred.** Record it as an obligation (SRL §9.2, ADR-backed semantic amendment) | Same Phase 4 review |
| DoD 3: core flows | Only what `E3-PRE-ADR-RECONNAISSANCE.md` §1–§3 already discloses | More detail becomes an execution plan |
| DoD 8 / Output Format: implementation plan, workstreams | **None.** No surfaces list, no migrations, no ordering | The directive forbids it; planning is the lanes' work after FREEZE_SHA |
| ADR template (`references/output-templates.md` §5): "Implementation Notes", "Migration Path" | Omit. Use the skeleton in §5 of this brief | Decision-only |
| Vocabulary: "canonical owner / author" | "ratified `authoritative_site`" with `authority_status` and `authority_scope` | ADR-065 terminology rule |

## 3. Evidence set — read and cite; do not regenerate

| Artifact | Use |
|---|---|
| `../00-authority/e3-sgsl-envelope-at-freeze.json` (sha256 `50ec7e5d…`) | The governed briefing. Verified byte-identical to a live `semantic_mediation(e3)` call on 2026-09-16 |
| `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml` | Route `ADR`, containment, `authoritative_site: null`. **Do not request a fresh Steward ruling**: the graph is unchanged, and the Steward is barred from weighing owners anyway |
| `../00-authority/E3-PRE-ADR-RECONNAISSANCE.md` | The two sites, the shared formula, inputs and landing, direct callers, invariants, prior decisions |
| `../00-authority/E3-BASELINE-FREEZE.md` §5, §8 | Contradiction state; the binding containment rules |
| `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5, §7 | Root cause; the required control class (§7.1 single named owner, subordinated) |
| `docs/80-adrs/ADR-039-measurement-layer.md` D3 + Approval Conditions | The frozen decision to conform to or supersede |
| `docs/80-adrs/ADR-065-…`, `ADR-066-…`, `ADR-067-…` | Firewall, briefing boundary, coordination boundary |
| `split-brain-authority` output for this directive | The candidate set. It never picks one |

**Do not call or touch:** `lane2.cli grant-gate` / `deny-gate`; anything under `tools/organism-graph/lane2/.cases/` or `.handoff/`; the graph sidecar, its schema, `sgsl/`, `lane2/`, `queries.py`; `steward_report.py`.

## 4. Completeness check — discharge the three human-decision triggers

| Trigger (from the envelope) | ADR-068 must state |
|---|---|
| `contested_or_unratified_authority` | Which site (existing or new) is the ratified `authoritative_site` for `loyalty-accrual-theo-basis` |
| `frozen_decision_conflict` | **Conform to** or **supersede** ADR-039 D3. Note that conforming does not lift ADR-039 above `approved_conditional` (Approval Condition 3 still requires SRM registration) |
| `ownership_or_semantics_unestablished` | The **subordination rule**: every other accrual path consumes the owner's value and never recomputes it. State it generically; surfaces beyond the two graph sites are sealed (`SEALED-DISPOSITIONS.md`, the human's) |

Key each candidate to the envelope's invariant ids (`inv-one-theo-authority`, `inv-durable-close-to-accrual-obligation`, `inv-ledger-balance-conservation`) and name the `required_controls` it satisfies by construction. Answer reconnaissance §6 item 2 (are the default-to-0 vs raise failure postures part of the ownership decision?) explicitly, either way.

Add the scope sentence: *seam-level only; neither deprecates nor endorses the wider Loyalty architecture.*

## 5. Skeleton

```markdown
---
id: ADR-068
title: <decision title>
status: Proposed            # Accepted only when the human signs H-2
date: YYYY-MM-DD
owner: Human (FIB §15)
decision_scope: >
  Seam-level only: the ratified authoritative_site for loyalty-accrual-theo-basis on e3,
  its subordination rule, and its relation to ADR-039 D3. Neither deprecates nor endorses
  the wider Loyalty architecture.
authority:                  # ADR-065 §2 fields — empty until H-2
  meaning: meaning-accrual-basis
  authority_scope: loyalty-accrual-theo-basis
  authoritative_site: null
  authority_status: contested
  ratified_by: null
  effective_from: null
  superseded_by: null
evidence_basis: <paths from §3, with the envelope sha256>
drafted_under: docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/90-status/H-2-directive.md
---

# ADR-068: <title>

## Status
## Context              <!-- the contradiction by label + anchor; the three triggers -->
## Decision Question    <!-- the three rows of §4 -->
## Candidates           <!-- per candidate: site; relation to D3; evidence by anchor; invariants
                             preserved; subordination rule; consequences; unresolved risks -->
## Recommendation       <!-- labelled as a recommendation to the human, with rationale -->
## Decision             <!-- blank until H-2; the human's words -->
## Consequences         <!-- architectural only; no workstreams -->
## Deferred Obligations <!-- SRM/SRL binding; ADR-039 back-annotation; graph authority fields — Phase 4 -->
## Non-Goals            <!-- no implementation plan, no surface list, no widening past e3 -->
```

The `authority` block uses exactly the ADR-065 §2 field set, so the Phase 4 graph update can copy it across without translation.

## 6. Traps

1. **Do not edit ADR-039.** `validate_governance.py` check C2.5 requires its exact status string `Approved (conditional — see Approval Conditions)`; changing it turns the governance binding RED mid-experiment. Record any supersession in ADR-068 only (GF-001).
2. **The graph keeps saying `contested` after H-2** until the Phase 4 delta. That is expected; do not edit the graph (HF-004).
3. **Site label ≠ code symbol (HF-001).** `mint_points_rpc` is a semantic label; its anchor `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276` is the body of `rpc_accrue_on_close`. Cite label and anchor together; do not "correct" the label.
4. **Stale line in `agentic-harness-authority`.** That skill says the coordinator drafts ADR-068 only after the decision is stated. The H-2 directive supersedes it for this pass. If you consult that skill for a boundary review, apply the directive.
5. **`lib/theo.ts` is disclosed (E-01)**: it is named in the frozen envelope's control gaps. You may cite it as a fact from the envelope. Classify it only as the envelope does (a TS computation surface without shared golden vectors, **not** a competing authority site). Do **not** decide its disposition in ADR-068: that stays sealed. The subordination rule stays generic.

## 7. Exit tripwires (read-only; report the results)

```bash
python3 tools/organism-graph/validate_governance.py | tail -1
#   expect: GREEN: 0 error(s), 0 human trigger(s), 9 standing review obligation(s)
cd tools/organism-graph && .venv/bin/python -m lane2.cli list-pending-gates   # must run from tools/organism-graph
#   expect: the case still suspended_for_human_gate, human_gate_decisions: []
```

Then stop. The next act is the human's H-2 decision, then `grant-gate --route ADR` with `--rationale` citing the ADR-068 path and blob SHA (the HF-003 workaround).
