# Direction — Org-Graph Retrofit for Machine-Readable Governance

**Status:** Provisional direction
**Purpose:** Extend the constitutional organism graph so it can govern not only service ownership, but also architectural decisions, control obligations, and SDLC routing.

## 1. Problem

The current organism graph is built primarily over the Service Responsibility Matrix. It provides a useful structural model of organs, authored meanings, relationships, invariants, and fractures.

The Loyalty RCA shows that structural ownership alone is insufficient.

LoyaltyService decayed through **point-of-need authority accretion under a missing-control substrate**:

* new computation and settlement paths were added locally;
* architectural intent remained mostly in prose;
* frozen decisions were not connected to executable controls;
* later work could bypass prior authority without triggering a gate;
* missing recovery and integrity states allowed failures to remain invisible.

The failure was not absence of design knowledge. It was the absence of machine-readable links between:

```text
ownership
→ architectural decision
→ invariant
→ required control
→ implementation evidence
→ SDLC gate
```

## 2. Direction

Retrofit the organism graph as a federated **governance control plane**.

The SRM remains the anatomical authority:

```text
SRM → who owns what
```

Frozen ADRs and other ratified decision artifacts provide constitutional memory:

```text
ADRs → what was decided, constrained, rejected, or superseded
```

The SDLC taxonomy provides procedural authority:

```text
SDLC taxonomy → which artifact, review, or gate is required next
```

The graph must connect these layers without duplicating their full prose.

## 3. New graph capabilities

The retrofit should allow the graph to represent:

### Decision bindings

Each important meaning, relationship, or invariant may reference the frozen decisions that govern it.

```yaml
governed_by:
  - ADR-039

decision_effect:
  - theo_materialized_at_close

decision_status: accepted
superseded_by: null
```

### Control obligations

A constitutional invariant must declare how it is enforced.

```yaml
required_controls:
  - admission_rule
  - contract_test
  - runtime_integrity_check
  - recovery_path
```

An invariant without an enforcement binding must be visible as a control gap.

### Authority-site constraints

For canonical derived meanings, the graph should distinguish:

* canonical author;
* permitted derived consumer;
* permitted non-authoritative estimate;
* prohibited competing author.

This directly targets point-of-need authority accretion.

### SDLC routing

The graph should determine whether a proposed change:

* conforms to an existing decision;
* requires implementation under an accepted direction;
* reveals missing enforcement;
* conflicts with a frozen ADR;
* requires an ADR amendment or superseding decision;
* requires investigation before admission.

## 4. Steward implications

The Steward should remain an admission-control agent.

Its ruling should expand from:

```text
affected organs
→ authority status
→ admissibility
```

to:

```text
affected organs
→ governing decisions
→ authority status
→ control coverage
→ required SDLC artifact
→ admissibility
```

The Steward must not interpret every governance document freely. It should consume normalized graph bindings to ratified artifacts and cite the source paths.

## 5. Initial retrofit exemplar

Use the Loyalty theo/accrual fracture as the first bounded exemplar.

The graph should be able to represent:

* the canonical theo authority;
* ADR-039’s close-time materialization decision;
* the minting path’s failure to consume the materialized value;
* the absence of an enforcing contract;
* the non-durable close-to-accrual obligation;
* the required remediation artifact and proof obligations.

The exemplar succeeds if the graph can distinguish:

```text
accepted decision not implemented
accepted decision implemented but bypassed
invariant present but unenforced
new authority site requiring rejection or human amendment
```

## 6. Guardrails

* Do not ingest the entire SDLC corpus into the graph.
* Reference authoritative artifacts by stable path, ID, status, and decision effect.
* Do not turn the graph into a code topology or document search engine.
* Do not claim an invariant is controlled merely because it is represented.
* Every control claim must resolve to executable or reviewable evidence.
* Preserve human authority over contested ownership and constitutional amendment.

## 7. Intended outcome

The organism graph evolves from a structural constitutional map into a machine-readable governance control plane that can:

* preserve architectural decisions through later development;
* detect missing control coverage;
* prevent duplicate authority from being introduced at points of need;
* route remediation through the correct SDLC artifact;
* and make governance enforceable rather than merely documented.
