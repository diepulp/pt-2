# Directive — Draft the First Constitutional Organism Map

**Directive ID:** `ORG-CONSTITUTION-DRAFT-001`  
**Status:** Proposed  
**Artifact to produce:** `D3LT-ORGANISM-CONSTITUTION-v0.md`  
**Baseline authority:** Current SRM  
**Methodological scaffold:** Zachman Framework interrogatives  
**Purpose:** Re-express every implemented SRM bounded context as an organ participating in one relational organism.

---

## 1. Mandate

Draft the first constitutional model of d3lt from the complete current SRM.

The draft must identify:

- every implemented bounded context;
- the question each context exists to answer;
- the facts or meanings it alone may author;
- what it consumes from other contexts;
- what it provides to other contexts;
- what history it preserves;
- what failure it regulates;
- what relationships are constitutional to the whole system;
- which cross-context obligations are durable, detectable, and recoverable.

The draft must describe the organism **as it currently exists**.

It must not:

- redesign services;
- create new bounded contexts;
- propose migrations;
- generate ADRs;
- prescribe implementation;
- hide known fractures;
- assume viability merely because code exists;
- collapse governance, topology, and remediation into one artifact.

### Explicit Non-Goals

The following are out of scope for v0 and must not be produced or attempted:

- generate a machine-readable graph sidecar;
- build Python traversal tooling;
- produce a Steward admission ruling;
- perform code-topology discovery;
- remediate listed fractures;
- prioritize future implementation slices.

The first version exists to make the organism visible.

---

## 2. Foundational Posture

The SRM is the anatomical baseline.

It already provides the nearest available inventory of:

- bounded contexts;
- write ownership;
- domain responsibility;
- table authority;
- service boundaries.

The constitution does not replace the SRM.

It reinterprets the SRM at organism level:

```text
SRM:
  what owns what

Constitution:
  why each organ exists
  what relationships make it part of the organism
  what must remain true for the organism to preserve identity and viability
```

Every SRM bounded context is initially treated as an **existing organ**, not automatically as a healthy or viable one.

Use restrained status language:

```yaml
organ_status:
  declared:
    meaning: exists in SRM

  implemented:
    meaning: runtime implementation exists

  exercised:
    meaning: used by a real workflow or meaningful integration path

  pressure_tested:
    meaning: survived explicit failure, invariant, or replay testing

  fractured:
    meaning: known competing authority, broken regulation, or semantic drift exists

  viability_unknown:
    meaning: insufficient evidence to judge
```

Do not use `viable` merely because a service runs.

---

## 3. Zachman Framework Utilization

The Zachman Framework interrogatives must be used as the drafting scaffold for every organ and every major relationship.

The six interrogatives are:

```text
What
How
Where
Who
When
Why
```

They are not to be treated as a generic checklist.

They are the coordinate system used to prevent the organism map from becoming a directory inventory or metaphorical data dump.

For this effort:

| Interrogative | Constitutional meaning |
|---|---|
| **What** | The facts, entities, state, and memory the organ owns or preserves |
| **How** | The transformations, decisions, and regulatory processes the organ performs |
| **Where** | The contextual and topological boundaries in which the organ operates |
| **Who** | The actors, roles, or other organs permitted to stimulate or consume it |
| **When** | The lifecycle events, temporal posture, sequencing, and settlement boundaries |
| **Why** | The existential purpose, invariants, and organism-level value of the organ |

The interrogatives must be answered at two levels:

1. **Organ level** — what each bounded context is.
2. **Relationship level** — what crosses between organs and under what obligation.

---

## 4. Constitutional Unit of Description

Describe each SRM bounded context using one minimal constitutional card.

```yaml
organ:
  name:
  srm_identity:
  current_status:

  why:
    existential_question:
    constitutional_function:
    organism_invariants_supported:

  what:
    authored_meanings:
    accepted_facts:
    preserved_memory:
    regulated_variables:
    forbidden_authority:

  how:
    transformations:
    decisions:
    regulatory_mechanisms:
    failure_detection:
    recovery_actions:

  where:
    bounded_context:
    owned_stores:
    runtime_boundaries:
    tenant_scope:

  who:
    authorized_actors:
    upstream_organs:
    downstream_organs:
    prohibited_writers:

  when:
    lifecycle_events:
    temporal_postures:
    settlement_boundaries:
    ordering_requirements:

  known_fractures:
  evidence:
```

The card must remain concise.

The purpose is not to document every method, DTO, route, or table.

The purpose is to reveal the organ’s constitutional role.

---

## 5. Organ-Level Zachman Questions

For every SRM bounded context, answer only the following.

### Why

- What existential question justifies this organ?
- What organism-level function would disappear if it did not exist?
- Which invariants does it help preserve?
- What must it never claim?

### What

- Which facts may it author?
- Which facts may it only consume?
- What state or memory does it preserve?
- Which variables must remain within viable bounds?

### How

- What transformations does it perform?
- What decisions may it make?
- How does it detect internal failure or drift?
- How does it recover without inventing a competing truth?

### Where

- Which bounded context contains it?
- Which stores and runtime boundaries belong to it?
- Where does its authority begin and end?
- Which tenant, casino, table, visit, or player anchors govern it?

### Who

- Which actors may invoke it?
- Which organs provide its inputs?
- Which organs consume its outputs?
- Who is forbidden from writing its state?

### When

- Which lifecycle events stimulate it?
- When does mutable state become settled?
- Which values are live, pinned, current, or historical?
- What ordering or timing guarantees matter?

---

## 6. Relationship Map

After the organ cards, create one relationship register.

Each cross-context edge must be described through the same interrogatives.

```yaml
relationship:
  name:
  from:
  to:

  why:
    organism_purpose:
    obligation_created:

  what:
    exchanged_meaning:
    authority_owner:
    preserved_provenance:

  how:
    transport:
    validation:
    idempotency:
    failure_detection:
    recovery_mechanism:

  where:
    source_boundary:
    destination_boundary:
    scope_anchors:

  who:
    producer:
    consumer:
    recovery_owner:

  when:
    trigger_event:
    temporal_posture:
    ordering:
    completion_condition:

  current_status:
  known_fractures:
  evidence:
```

The constitution’s relationships are more important than its organs.

An organism may contain well-defined organs and still fail because the relationships between them are unregulated.

---

## 7. Constitutional Relationship Test

For every cross-context relationship, answer:

1. What meaning crosses this boundary?
2. Which organ remains authoritative for it?
3. Why does this relationship exist?
4. What obligation is created in the receiver?
5. When is that obligation considered fulfilled?
6. How does the organism detect that it was not fulfilled?
7. Who owns recovery?
8. Does transport preserve authority, temporal posture, and provenance?
9. Can the receiving organ mutate or reinterpret the meaning?
10. Which failure state is visible to the organism?

An edge lacking answers to obligation, failure detection, and recovery is not yet a regulated physiological connection.

It is merely integration.

---

## 8. Drafting Sequence

### Pass 1 — SRM Anatomy

Extract every current bounded context directly from the live SRM.

Rules:

- no omissions;
- no additions;
- no renaming without explicit alias mapping;
- no health claims;
- no remediation.

Output:

```text
complete organ inventory
```

### Pass 2 — Zachman Organ Identity

Create one constitutional card per bounded context.

Use the six interrogatives to establish:

- existential role;
- authored meaning;
- transformation;
- context boundary;
- actors and dependencies;
- lifecycle and temporal posture.

Output:

```text
constitutional organ cards
```

### Pass 3 — Constitutional Circulation

Map only cross-context exchanges already declared or implemented.

Examples:

```text
Rating Slip → Loyalty
Finance → MTL
Table Context → Reporting
Casino → all tenant-scoped organs
Staff/Auth → all mutation boundaries
```

Use the relationship card and all six interrogatives.

Output:

```text
cross-context relationship register
```

### Pass 4 — Regulation

Classify every relationship by current regulatory mechanism:

```yaml
regulation:
  transactional_atomicity:
  durable_propagation:
  idempotent_receipt:
  replayability:
  failure_visibility:
  recovery_owner:
```

Allowed classifications:

```text
proven
implemented_unproven
partial
absent
unknown
```

Output:

```text
regulatory topology
```

### Pass 5 — Constitutional Fractures

Record contradictions where:

- two organs author the same meaning;
- one organ writes another organ’s state;
- an obligation has no durable representation;
- a surface recomputes another organ’s meaning;
- temporal posture changes across a boundary;
- provenance disappears;
- no organ owns recovery;
- vocabulary changes between organs;
- an implemented edge contradicts SRM ownership;
- one Zachman interrogative remains materially unanswered.

Output:

```text
fracture overlay
```

Stop after this pass.

Do not remediate.

---

## 9. First-Draft Completion Gate

Version 0 is complete when:

- every SRM bounded context has one organ card;
- every card addresses all six Zachman interrogatives;
- every known cross-context edge has a relationship card;
- every edge identifies exchanged meaning and authority owner;
- temporal posture is visible;
- unregulated obligations are visible;
- fractures are attached to organs or relationships;
- unknowns remain explicit;
- no new architecture has been proposed;
- no feature roadmap has been generated;
- the whole document remains readable in one sitting.

**Scope of "every known cross-context edge":** v0 maps the high-level
cross-context relationships already declared in the SRM or in already-known
governance artifacts (ADRs, published DTO contracts, existing directives). It
does **not** require exhaustive code tracing, implementation archaeology, or
full code-topology discovery to enumerate edges. An edge is "known" when a
governance artifact declares it — not when it could be found by exhaustive
repository search.

The completion gate therefore:

- maps high-level SRM/governance-known relationships only;
- does not require exhaustive code tracing;
- does not produce tooling artifacts.

The purpose of v0 is not exhaustive correctness.

It is to make the organism visible for the first time.

---

## 10. Initial Organism Identity

Use the following as a provisional organism-level header.

```yaml
organism:
  name: d3lt

  kind:
    casino operational intelligence and accountability system, player tracker

  existential_function: >
    Preserve a coherent, auditable account of casino floor activity,
    player participation, financial movement, compliance obligations,
    table operations, and earned rewards so operators can act without
    manufacturing competing truths.

  constitutional_invariants:
    - one authored meaning has one owner
    - tenant and casino scope are preserved across every exchange
    - settled facts are not recomputed from mutable live inputs
    - corrections preserve history
    - derived surfaces retain provenance and completeness
    - cross-context obligations are detectable when unfulfilled
    - consumers do not acquire authoring authority through convenience
    - temporal posture remains explicit
    - recovery ownership exists for every critical obligation
```

This header is provisional.

It may be corrected by the organism draft.

It must not be expanded into a manifesto.

---

## 11. Seed Organ Inventory

The drafting process must reconcile this list against the live SRM.

Do not assume the seed is complete.

```text
CasinoService
Staff/Auth
PlayerService
VisitService
RatingSlipService
TableContextService
TableInventoryAccounting
FinanceService
MTLService
LoyaltyService
RecognitionService
AuditService
Reporting / Shift Intelligence
Printing / Delivery
```

Where a listed item is not an independent SRM bounded context, classify it as:

```text
suborgan
effector
regulatory mechanism
projection organ
external dependency
```

Do not promote directory structure into constitutional anatomy.

---

## 12. Example of Zachman Application — Loyalty

> **Non-authoritative and optional.** This example illustrates the *shape* of a
> filled-in organ card only. It is not a template that makes Loyalty central,
> not a canonical Loyalty card, and not a starting point for analysis. During
> constitution drafting it must **not** be expanded into a Loyalty remediation
> plan, and Loyalty must not be treated as the center of the organism because it
> happens to be the worked example here. Every organ receives equal, restrained
> treatment.

This example is illustrative only.

```yaml
organ:
  name: LoyaltyService
  srm_identity: Reward Context
  current_status: implemented_but_constitutionally_fractured

  why:
    existential_question: What is this gameplay worth in rewards?
    constitutional_function: >
      Transform eligible play into immutable reward movement and govern
      its spendability.
    organism_invariants_supported:
      - settled rewards are not recomputed from live policy
      - reward movement has one owner

  what:
    authored_meanings:
      - loyalty movement
      - accrual settlement
      - redemption
    accepted_facts:
      - rated-play telemetry
      - visit context
      - casino policy
    preserved_memory:
      - loyalty_ledger
    regulated_variables:
      - duplicate accrual
      - spendable points
      - settlement integrity
    forbidden_authority:
      - gameplay telemetry
      - visit lifecycle
      - financial ledger fact

  how:
    transformations:
      - gameplay basis to theo-derived points
      - points to reward entitlement
    decisions:
      - accrual eligibility
      - redemption eligibility
    regulatory_mechanisms:
      - idempotency key
      - append-only ledger
    failure_detection:
      - incomplete
    recovery_actions:
      - incomplete

  where:
    bounded_context: LoyaltyService
    owned_stores:
      - loyalty_ledger
      - loyalty policy and reward stores
    tenant_scope:
      - casino_id
      - player_id

  who:
    authorized_actors:
      - pit boss
      - authorized staff
    upstream_organs:
      - RatingSlipService
      - VisitService
      - CasinoService
    downstream_organs:
      - Player 360
      - Recognition
      - Reporting
      - Printing
    prohibited_writers:
      - RecognitionService direct ledger mutation

  when:
    lifecycle_events:
      - rating slip close
      - reward redemption
    temporal_postures:
      - live estimate
      - settled movement
      - current position
    settlement_boundaries:
      - base accrual settlement
      - redemption settlement
```

The incomplete regulatory fields are not a drafting failure.

They are constitutional findings.

---

## 13. Meta-Skill Boundary

This directive does not yet define the meta-skill implementation.

It defines the first artifact the meta-skill will eventually maintain.

The future meta-skill’s responsibility will be:

```text
observe organism
→ interpret proposed change through the constitutional graph
→ identify affected organs and relationships
→ test Zachman completeness
→ determine developmental prerequisites
→ delegate bounded work
→ re-observe and update the organism
```

For version 0, no delegation machinery is required.

The only task is to draft the organism constitution from the SRM using Zachman interrogatives as the coordinate system.

---

## 14. Closing Rule

> Do not judge or repair the organism while drafting its anatomy.

Version 0 must expose:

- what organs exist;
- why they exist;
- what they own;
- how they transform meaning;
- where their authority begins and ends;
- who may stimulate or consume them;
- when their facts become settled;
- which relationships lack regulation.

Only after the whole organism is visible should later work decide what must heal, differentiate, merge, or die.
