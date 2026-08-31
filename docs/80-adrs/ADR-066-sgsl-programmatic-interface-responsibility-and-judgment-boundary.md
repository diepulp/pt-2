---
id: ADR-066
title: SGSL Programmatic-Interface Responsibility and Judgment Boundary
status: Accepted
date: 2026-08-31
owner: Human (containment rule, FIB §5.1a/§11)
decision_scope: >
  The durable containment boundary between three responsibilities: (1) the already-proven,
  deterministic Org Graph / Steward mechanics (queries.py, steward_report.py,
  validate_governance.py); (2) the new SGSL / Lane 1 queryable interface, which exposes,
  composes, normalizes, types, and bounds that existing capability; and (3) the judgment
  tier, which selects among governance-permitted alternatives and stays outside the
  interface entirely. Ratifies evaluate_seam as a CHECKING operation (what does current
  governance permit and why) and forecloses reading it as a SELECTING operation (which
  permitted course to take). Does not define any implementation shape, identity scheme,
  taxonomy, or packaging — those remain PRD/EXEC content.
triggered_by: >
  A first PRD draft (PRD-095 v0.1) was forced to make downstream contract and
  implementation decisions — an identity scheme for a new public contract, taxonomy
  granularity, a determinism definition — before the governing responsibility boundary
  had been ratified, and an audit surfaced a P0-level contradiction between that PRD's
  own "extract logic" wording and its own "existing modules are read-only" invariant.
  The identity scheme and serialization definition were never themselves ADR-worthy;
  the missing SGSL/judgment boundary was. The underlying risk both findings share: without one frozen,
  ratified containment statement to check every future PRD/EXEC decision against, the
  phrase "semantic layer" invites scope to drift toward a new reasoning engine — exactly
  backwards from what the implementation-reality correction established. The API
  investigation (ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md, SGSL-CAPABILITY-GAP-MAP.md)
  found most of Lane 1's required capability already exists; that finding shrinks the
  legitimate scope of this work, and this ADR exists to keep it shrunk.
scope_authority: FIB-software-governance-semantic-layer-AUTHORITATIVE.md (ratified 2026-08-17, corrected 2026-08-29)
related:
  - FIB-software-governance-semantic-layer-AUTHORITATIVE.md
  - FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md
  - FIB-constitutional-graph-steward.md   # §10 — route selection is judgment, never preordained; the invariant this ADR extends to the interface layer
  - ADR-065   # observed-vs-ratified authority firewall — the mechanism-layer companion this ADR extends to the interface layer
  - SGSL-CAPABILITY-GAP-MAP.md   # evidentiary basis: 7 of 8 requirement-groups are RETAIN/ADAPT/EXTRACT/COMPOSE against existing code
---

# ADR-066: SGSL Programmatic-Interface Responsibility and Judgment Boundary

## Status

Accepted. Records the containment rule that governs every SGSL PRD/EXEC decision going forward, including the one this ADR retroactively corrects (PRD-095 v0.1, discarded).

## Context

The original Lane 1 intent, stated plainly: take the Steward's already-proven governance intelligence — currently terminating in a static ruling/report — and make that intelligence **programmatically queryable** by agents through a bounded, machine-readable interface. Nothing more.

The implementation-reality investigation (`ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md`, `SGSL-CAPABILITY-GAP-MAP.md`) made that intent **smaller**, not larger: most of the required capability — query traversal, deterministic route-set derivation, escalation-trigger derivation, structured per-block evidence — already exists as tested code. The FIB was corrected accordingly (`FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md`): extract and harden what exists; do not build a new engine.

Despite that correction being on record, a first PRD draft (PRD-095 v0.1) was forced to make downstream contract and implementation decisions before the governing responsibility boundary had been ratified — an identity scheme for `get_evidence`'s `claim_id`, uncertainty-taxonomy granularity, a determinism/equality definition — and an audit caught a real P0 contradiction: the PRD promised existing modules are never amended, while its own workstream language ("extract envelope-assembly logic") was ambiguous enough to be read as code relocation. Neither the identity scheme nor the serialization definition was itself ADR-worthy; the missing SGSL/judgment boundary was. That ambiguity is a symptom, not the disease. The disease is that no single, ratified, terse statement exists yet for a PRD/EXEC author to check a proposed capability against — so each drafting pass re-derives intent from FIB prose and can drift a little further each time. This ADR is that statement.

The keystone of the drift risk is `evaluate_seam`. Two readings are both grammatically available from the FIB's illustrative language:

- **Checking (Lane 1):** "Tell the Steward/agent what governance currently permits, and why."
- **Selecting (not Lane 1):** "Decide which permitted course the Steward/agent should take."

The implementation already embodies the first reading deliberately — `derive_permitted_sdlc_routes` and `derive_human_decision_triggers` are deterministic and already exist; route *selection* happens exclusively in the `constitutional-graph-steward` worker skill's LLM-reasoned procedure, and the base arc's own `FIB-constitutional-graph-steward` §10 forbids preordaining that selection by any PRD or EXEC. This ADR ratifies that existing boundary. It does not invent a new one.

## Decision

**Lane 1 SHALL expose the existing deterministic governance capability as a bounded, machine-readable semantic interface. It SHALL NOT duplicate the underlying Org Graph / Steward mechanical engine, and it SHALL NOT assume authority to perform judgment-tier selection among governance-permitted alternatives.**

This produces three contained responsibilities, and every future PRD/EXEC decision is checked against which of the three it falls in:

```text
EXISTING ORG GRAPH / STEWARD MECHANICS
        │
        │ already knows how to derive
        ▼
 facts • evidence • authority
 permitted routes • escalation
        │
        ▼
────────────────────────────────────
 SGSL / LANE 1 QUERYABLE INTERFACE
────────────────────────────────────
 expose • compose • normalize
 type • bound • make queryable
        │
        ▼
 query_governance()
 evaluate_seam()
 get_evidence()
        │
        ▼
────────────────────────────────────
 JUDGMENT BOUNDARY
────────────────────────────────────
 Steward / human / future agent
 selects among permitted alternatives
```

1. **`query_governance` and `get_evidence` are exposure operations.** They surface, compose, and normalize facts the existing mechanics already derive. They do not derive a new fact class.
2. **`evaluate_seam` is a CHECKING operation, ratified here, not a SELECTING one.** It returns what current governance permits and why — the permitted-route *set*, escalation triggers, constraint findings, authority state — sourced from `derive_permitted_sdlc_routes`, `derive_human_decision_triggers`, and `validate_governance.py`, wrapped rather than reimplemented. It does not decide which permitted course to take. That selection remains the `constitutional-graph-steward` worker skill's (or, downstream, a human's) exclusive act.
3. **Existing mechanics are consumed, never duplicated.** SGSL imports, invokes, or composes `queries.py` / `steward_report.py` / `validate_governance.py`; it does not reimplement their logic inside the new interface package. Where a PRD/EXEC finds this impossible for some required capability, that is itself a finding requiring escalation back to this ADR or the FIB — never a silent workaround.
4. **The judgment boundary is a hard stop, not a design preference.** Nothing in the interface's contract shape, field naming, or optional capabilities may be read as authorizing route selection, admissibility determination, or authority ratification inside SGSL.

**This ADR explicitly does NOT authorize:** a new reasoning engine; new governance decision semantics, authority rules, or deterministic judgments beyond those already derived by the existing mechanics; deterministic route selection; ontology expansion; graph redesign; an MCP or other transport implementation; Lane 2 orchestration or coordination; Loyalty remediation itself; or generalized agent coordination. Any of these requires its own ratified directive, not an inference from this ADR or from the SGSL FIB's existence.

**This is not a ban on interface-level semantics the SGSL FIB already authorizes.** Focus-ref/subject normalization, typed `unsupported_scope` and `insufficient_evidence` representation, derivation provenance, and evidence addressing do not change constitutional meaning — they package meaning the existing mechanics already derive, or represent the *absence* of a mechanical answer, neither of which is a new governance decision. These remain PRD/EXEC concerns, not violations of this ADR by proximity to the word "semantics."

**This ADR explicitly does NOT decide** (remains PRD/EXEC content, to be authored *after* this ADR, checked against it rather than substituting for it): the `focus_ref` naming convention; the `get_evidence` / `claim_id` identity scheme; the governed-uncertainty taxonomy's exact enum members and granularity (finding-level vs. envelope-level status); the determinism/equality definition used by parity tests (e.g. canonical serialization); exact Python packaging and module layout; the evidence-lookup shape; and the parity-fixture design. A PRD that settles these without contradicting the three-way boundary above is conforming; a PRD that uses any of them as a backdoor to expand the boundary is not.

## Consequences

**Positive.** Every future SGSL PRD/EXEC decision is checkable against one frozen, three-line boundary instead of being re-derived from FIB prose each drafting pass — the exact gap whose absence let PRD-095 v0.1 drift. `evaluate_seam`'s meaning is now a ratified fact, not an interpretation a PRD author reconstructs from illustrative FIB language. The phrase "semantic layer" can no longer quietly imply a new engine; this ADR is citable the same way ADR-065 is cited against authority-capture drift.

**Negative / cost.** This ADR settles nothing about implementation shape — a PRD/EXEC is still required, and still does real design work, before any code is written. That is intentional cost: separating "is this the right boundary" from "is this a good identity scheme" keeps each decision checkable independently, but it does mean two documents (this ADR, then a PRD) where a single document might feel faster. The trade favors correctness over speed here because the boundary, once crossed in shipped code, is far more expensive to walk back than an extra drafting pass.

**Boundary preserved.** This is the interface-layer extension of the same invariant `FIB-constitutional-graph-steward` §10 and `ADR-065` already enforce at the mechanism layer: route selection and authority ratification are judgment, never derivable, never preordained by a PRD, EXEC, or this ADR itself.

## Non-Goals

- Not defining `focus_ref`, `claim_id`, the uncertainty taxonomy's enum members, canonical serialization, Python packaging, the evidence-lookup shape, or parity fixtures — PRD/EXEC content, deliberately left open here.
- Not authorizing any Lane 2/3 capability (scheduling, orchestration, execution graph) — `FIB` §13 remains its own, separately-gated boundary, untouched by this ADR.
- Not re-deciding `evaluate_seam`'s meaning — this ADR *ratifies* the boundary the implementation already embodies (per the API investigation); it does not invent a new one.
- Not resolving the Loyalty `e3` authority question itself, nor any remediation of it — unaffected, out of scope, per `ADR-065`.
