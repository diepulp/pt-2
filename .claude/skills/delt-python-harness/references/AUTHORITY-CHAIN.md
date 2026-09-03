# Authority chain — which document decides what

Read the governing document **directly**. Summaries drift, and several of this arc's recorded defects were
summary drift caught only by direct inspection. This file tells you which door to open.

## The chain, in force order

| Layer | Document | Decides |
|---|---|---|
| **Scope authority** | `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` | What is in scope at all; what is an expansion trigger; which questions route to a human (§15) |
| **Proof oracle** | `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md` — **FROZEN** | What "correct" means, externally. 12 predicates / 14 checks. **Frozen before the PRD, deliberately** |
| **Architecture decision** | `docs/80-adrs/ADR-067-lane-2-coordination-boundary.md` | The four boundaries: **-A** coordination authority, **-B** runtime and reopening, **-C** execution boundary, **-D** durable semantic identity |
| **Security note** | `docs/30-security/SEC-NOTE-LANE-2-CONTROL-PLANE.md` | Threats **T1–T8**, controls **C1–C8**, deferred risks. `security_posture: conditionally_sound` |
| **Product requirement** | `docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md` | AC-1…AC-21; **Appendix C** is the field schema and authority assignment |
| **Execution spec** | `docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md` | Workstreams, phases, gates, `DEC-097-*` decisions, `V-1…V-5` verified facts |
| **Amendments** | `docs/00-vision/agentic-loop/SGSL/LANE-2/30-reference/adr-067-amendments.md` | Dispositions recorded upstream of the PRD |

**Numbering trap.** PRD-**096** pairs with EXEC-**097**, not EXEC-096. `EXEC-096-sgsl-post-lane1-assembler.md`
already exists and belongs to the closed assembler arc. The two counters collided. Cite **EXEC-097**, never
"EXEC-096", in any downstream artifact.

## Citation forms that are binding

- **`ADR-067-A` / `-B` / `-C` / `-D` plus a section** — `ADR-067-B §2.4`. Never a bare section number that may
  move between revisions.
- **Oracle predicates** by identifier — `P11a-ii`, not "the smallness one".
- **Acceptance criteria** by identifier — `AC-14`.
- When two documents disagree, **record which one governs** rather than picking the reading that makes your
  code correct. Misattributing a finding to the wrong document is itself a defect — AC-2 being stricter than
  oracle P4 is the worked example.

## Lane 1, as shipped

The surface Lane 2 consumes, at `tools/organism-graph/sgsl/`:

| Module | Holds |
|---|---|
| `contract.py` | The typed result dataclasses, including `SemanticMediationResult` (line ~488) and `DerivationProvenance` (~136) |
| `assembler.py` | `semantic_mediation(subject: str, seam_id: str \| None = None) -> SemanticMediationResult` (line ~210) |
| `service.py`, `evidence.py`, `derivation.py` | `query_governance`, `evaluate_seam`, `get_evidence` and their support — **none of which Lane 2 may call** |

`semantic_mediation` composes `query_governance` and `evaluate_seam` into one envelope. It calls
`get_evidence` **zero** times by design: `evidence` is `query_governance`'s own `traversal_evidence` verbatim,
because the ratified schema's field description forbids inventing evidence that does not exist upstream. A
Lane 2 that "just needs `get_evidence`" is threat **T6** in progress.

`semantic_mediation` fails closed as `invalid_request` when an explicitly supplied `seam_id` disagrees with
the subject's resolved curated mapping — checked before either primitive runs. `internal_failure` is reserved
for a structural graph defect, never for two well-formed caller arguments disagreeing.

## Running things

```bash
cd tools/organism-graph

# Lane 2 gates — canonical runner, exit code is the evidence.
# NOT `python3 test_lane2_*.py`: the glob expands and Python runs only the FIRST
# file (the rest become sys.argv), and bare `python3` is the SYSTEM interpreter,
# which has no langgraph. Both are false-green paths (EXEC-097 audit P0-2).
PY=./.venv/bin/python
"$PY" verify_lane2_script_tests.py || exit $?          # O-2 shape guard, runs first
for f in test_lane2_*.py; do [ -f "$f" ] || continue; "$PY" "$f" || exit $?; done

# Standing Lane 1 regression — must stay green
python3 test_sgsl_parity.py && python3 test_sgsl_assembler.py && python3 run_golden.py \
  && python3 test_steward_report.py && python3 test_governance_binding.py

# Containment comparison — proves no Lane 1 envelope amendment
git hash-object sgsl/*.py requirements.txt \
  ../../docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml \
  | diff - ../../docs/00-vision/agentic-loop/SGSL/LANE-2/90-status/PRD-096-baseline-hashes.sha
```

Imports are **flat**, not dotted: `import queries`, `from load_graph import load_graph`. Dotted
`tools.organism_graph...` fails — the directory has a hyphen and Python does not normalize `-` to `_`. Run out
of `tools/organism-graph/` or set `PYTHONPATH=tools/organism-graph`.

**Redirect large output to a file and read it selectively** — the agent runner buffers stdout in memory and
large output crashes the session. This is a project-wide rule, not a Lane 2 one.

## Threats and controls, one line each

| | Threat | Control |
|---|---|---|
| T1 | Checkpoint becomes a shadow governance database *(drift, not attack — highest likelihood)* | **C1** checkpoint is a cache, never an authority |
| T2 | Forged or replayed human-gate decision on resume | **C2** decision bound to case **and** to the state it was granted against |
| T3 | Unbounded write authority over the checkpoint | **C3** per-field mutation authority, **enforced not documented** |
| T4 | Stale semantic basis undetectable on resume *(no digest exists in the envelope)* | **C4** basis established on resume; **Lane 2 may not mint digests locally** |
| T5 | Authority capture via `CaseState` — ranking, scoring, a merged settled-value | **C5** structural absence |
| T6 | Lane 2 becomes an accidental second SGSL | **C6** `semantic_mediation()` as sole intake |
| T7 | Execution success mistaken for governed resolution | **C7** convergence is a governance predicate |
| T8 | Filesystem-layering rule silently widened by a new module | **C8** placement outside `sgsl/` |

## What is out of scope, inherited and not re-litigable

No coordinator write authority over `authoritative_site`; no ranking/scoring/tie-breaking of competing sites;
no collapse of `observation_status` and `authority_status`; no LLM-selected governance routing,
unconditionally; no LangGraph Platform/Server, client SDK, hosted control plane, or tracing SaaS; no
generalized replay engine, workflow scheduler, multi-case scheduler, or replay/observability UI; no Lane 3
runtime selection or scheduling — **Lane 3's gate stays shut**; no local minting of digests or snapshot
identity; no second remediation case; no reusable coordination framework; no amendment of the Lane 1 envelope
contract by any Lane 2 artifact.

The operator surface is a **CLI pair and nothing more**: `list-pending-gates` (reads the suspended case, its
pending gate, preserved evidence, required authority) and `grant-gate` / `deny-gate` (writes the human-only
leaves). A new operator-visible surface unrelated to supervising the case is an expansion trigger.
