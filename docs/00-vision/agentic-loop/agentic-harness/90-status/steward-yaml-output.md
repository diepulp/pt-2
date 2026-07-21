## Invoking the skill

There are three ways in, depending on what you actually want:

**1. Mechanical tier only (deterministic, no LLM judgment) — just run the CLI:**
```bash
pip install --user -r tools/organism-graph/requirements.txt   # once
python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
```
This prints the ruling with the six judgment fields still stubbed as `requires_skill_judgment`. Anyone can run it; same bytes every time. Any request other than the one curated string **fails closed** (exit 1, empty stdout).

**2. Full adjudicated ruling — trigger the skill in chat:**
> *"run the steward on 'stabilize loyalty accrual'"* &nbsp;(or *"produce the admission ruling"* / *"adjudicate this ruling"*)

That fires `constitutional-graph-steward`. The LLM then runs the same CLI via Bash, copies the mechanical fields through verbatim, reasons out the six judgment fields, reconciles against diagnosis §5, and emits the finished ruling. If you want the recorded artifact, it writes `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml` — the **only** file it ever writes.

**3. Inside build-pipeline** — a workstream agent is dispatched with the skill (this is how WS4 produced `final-v0.yaml`). You don't do anything extra; the pipeline invokes it.

You do **not** call `queries.py` or the skill as a service — the skill is instructions + a 4-tool allowlist that activates on the trigger phrase.

---

## What the YAML output looks like

One document, three logical bands. Using the proven exemplar output, annotated:

```yaml
# ── IDENTITY / REPRODUCIBILITY SPINE ─────────────────────────────
request: stabilize loyalty accrual
request_mapping: curated_v0            # curated, not NL-inferred
graph_version: 0.1.0
graph_artifact_sha: 7b32b4c3…          # pins the exact graph state (staleness detector)

# ── MECHANICAL TIER (CLI-filled, verbatim, deterministic) ────────
traversal_evidence:                    # the path IS the justification (11 strings)
- loyalty-service -[consumes]-> rating-slip-service (e3)
- rating-slip-service -[authors]-> meaning-accrual-basis …
affected_organs: [rating-slip-service, loyalty-service]
affected_edges:
- {id: e3, from: loyalty-service, to: rating-slip-service, type: consumes, constitutional: true, …}
affected_meanings:
- {id: meaning-accrual-basis, authors: [loyalty-service, rating-slip-service],
   contested: true, classification: split_brain_fracture}
implicated_invariants: [inv-01, inv-09]
known_fractures: [f-1, f-2]
observed_sibling_hazards: [e7, e10, e13, e17, e18]
authority_status: contested
temporal_posture: live estimate -> settled movement   # e3.regulation.temporal_posture (L-07)  ← DEC-BUILD-1 comment
obligation_status: absent
failure_visibility: incomplete                          # e3.regulation.failure_detection        ← DEC-BUILD-1 comment
recovery_owner: null
human_decision_required: true          # mechanically forced whenever authority_status == contested

# ── JUDGMENT TIER (the six fields the SKILL overwrites) ──────────
human_decision_reason: >-              # (1) why a human must decide — names NO owner
  meaning-accrual-basis carries two authors edges … which organ owns the accrual
  basis is a constitutional-identity question … routed to a human ADR.
admissibility:
  decision: admit_with_containment     # (2) the verdict
  admitted_scope: >-                   # (3) the ONE thing admitted
    The RatingSlip->Loyalty accrual exemplar only (edge e3) — no producer
    expansion, no consumer/surface migration.
  explicit_exclusions:                 # (4) deferred scope refused
  - deferred-issuance
  - deferred-liability
  - deferred-balance-projection
  - player360-dashboard-service
  containment:                         # (5) actions FORBIDDEN inside the admitted slice
  - do not connect any consumer to loyalty_outbox until the envelope is canonical (L-06)
  - do not add surfaces that recompute point value client-side
  - do not introduce a third balance representation
  - do not resolve the contested meaning-accrual-basis ownership inside the Steward (FIB §15)
  - do not promote the observed sibling hazards (e7, e10, e13, e17, e18) to prerequisites
next_artifact:                         # (6) the handoff — then STOP
- ADR
```

### How to read it / what to trust

- **The whole document validates against the frozen schema** (`STEWARD-RULING-SCHEMA-v0.yaml`, Draft 2020-12, `additionalProperties: false`). If it doesn't, the CLI emits nothing — a partial ruling is impossible.
- **Mechanical vs judgment:** everything above the `human_decision_reason` line is fact the CLI computed and the skill copied byte-for-byte; the six annotated fields are the skill's bounded opinion. That line is where "computed" ends and "adjudicated" begins.
- **Two list fields that look similar but aren't:** `explicit_exclusions` = scope it *refused to admit*; `containment` = dangerous actions forbidden *inside what it did admit*. (Terminal-proof predicate #2 — no outbox consumer / no client-side point value / no third balance — lives in `containment`, not exclusions.)
- **The escalation tell:** `human_decision_required: true` + a reason + `next_artifact: [ADR]` + **no owner named anywhere** = the Steward classified the contested ownership and routed it to a human rather than resolving it (FIB §15). This is the signal that it stayed inside its authority.
- **The two `# …` comments** on `temporal_posture`/`failure_visibility` are DEC-BUILD-1 provenance for the Option-A direct reads — the frozen schema has no field for them, so they ride as comments. Preserve them; don't expect a `direct_graph_evidence:` key.

### What it is *not*
No `graph_delta`, no migration, no code — the ruling **decides**, it does not fix. The output is a decision record plus a one-item handoff (`[ADR]`), and the skill stops there. `next_artifact` tells you the *next human artifact to author*, not something the Steward will produce.

To verify any output you get: `python3 tools/organism-graph/test_steward_report.py` (6/6 = schema-valid, mechanical-matches-golden, four terminal predicates, read-only).