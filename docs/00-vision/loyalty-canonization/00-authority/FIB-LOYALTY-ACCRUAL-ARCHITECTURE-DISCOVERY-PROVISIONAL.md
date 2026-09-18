# FIB — Loyalty Accrual Architecture Discovery and Canonicalization

**Status:** PROVISIONAL / NOT RATIFIED  
**Working title:** Loyalty Architecture Recovery  
**Subject:** Loyalty points accrual and its adjacent producer / consumer architecture  
**Predecessor:** Dual-Swim-Lane `e3` remediation experiment — **FAIL-CLOSED / SUPERSEDED AS AN EXECUTION DIRECTION**  
**Purpose:** Use the existing Steward, SGSL, organism graph, repository evidence, and architectural expertise to derive a coherent, minimal target architecture for Loyalty accrual before authorizing implementation remediation.

---

## 1. Intent

The current Loyalty `e3` split-brain is thoroughly documented.

It exposes:

- multiple locations capable of evaluating theo;
- unclear authority over the accrual basis;
- duplication across SQL and TypeScript surfaces;
- timing differences between measurement and accrual;
- downstream consumers coupled to different representations;
- governance artifacts that describe portions of the intended model without forming one simple end-to-end architectural contract.

The previous execution direction treated `e3` primarily as a seam to remediate.

That direction is now **fail-closed**.

No implementation experiment proceeds from the assumption that one of the presently competing sites is necessarily the correct future architecture.

The new arc uses the machinery already built to answer the more fundamental question:

> **What is the smallest coherent architecture that allows Loyalty points to accrue from player activity and propagate to legitimate consumers without duplicated authority, hidden re-derivation, or unnecessary representations?**

The existing implementation is evidence.

It is not the target architecture by default.

### 1.1 Primary terminal result

The primary terminal output of this FIB is:

> **A bounded, evidence-backed target architecture for Loyalty accrual and its adjacent producers and consumers, sufficiently coherent to become the authoritative architectural input to a later implementation / migration FIB.**

Reconnaissance is supporting evidence.

It is not the terminal deliverable.

This arc does not succeed merely because the current system has been mapped accurately.

It succeeds only if that evidence is synthesized into a simpler, explicit target architecture.

---

## 2. Agenda Correction

The harness was introduced to provide a more holistic view of the application and expose implementation drift that local feature work could not reliably see.

During the `e3` arc, the machinery progressively narrowed onto:

```text
Which existing theo computation site should win?
```

That framing is now considered too narrow.

The architectural problem precedes the site-selection problem.

The correct sequence is:

```text
understand the system
        ↓
identify domain responsibilities
        ↓
identify legitimate cross-boundary facts
        ↓
identify accidental duplication / authority accretion
        ↓
derive a minimal target architecture
        ↓
human ratifies the target architecture
        ↓
only then define remediation / migration work
```

This FIB therefore prohibits implementation-first reasoning.

---

## 3. Governing Question

The primary question is:

> **What should the Loyalty accrual architecture be, given the system's actual responsibilities, established governance, implementation reality, and downstream obligations?**

Supporting questions include:

1. What responsibility properly belongs to RatingSlip / measurement?
2. What responsibility properly belongs to Loyalty?
3. What exact fact or facts should cross from measurement into Loyalty?
4. Where should loyalty policy be applied?
5. What constitutes the authoritative accrued-loyalty fact?
6. Which consumers legitimately require that fact?
7. Which consumers currently reconstruct or re-derive information they should consume instead?
8. Which current theo or points helpers represent legitimate computation, reference/test logic, presentation logic, or accidental duplicated authority?
9. Which existing ADR decisions remain structurally sound?
10. Which decisions represent historical implementation accommodation rather than desirable target architecture?
11. What architecture minimizes duplicated computation, representations, reconciliation machinery, and cross-context knowledge?

The arc MUST NOT begin by assuming that the answer is:

- `rpc_close_rating_slip`;
- `rpc_accrue_on_close`;
- `lib/theo.ts`;
- a new service;
- a new event;
- or any other preselected implementation mechanism.

---

## 4. Semantic Definitions

The following terms are fixed for this arc to prevent agenda drift.

### 4.1 Current implementation

What exists in the repository today.

Current implementation is descriptive evidence only.

Its existence does not grant architectural legitimacy.

### 4.2 Existing governance

Ratified ADRs, Steward rulings, SGSL output, graph invariants, authority state, and other accepted canonical constraints.

Existing governance constrains the design unless explicitly superseded through human authority.

### 4.3 Target architecture

A proposed future responsibility and information-flow model derived from:

```text
governed intent
+
implementation reality
+
domain responsibility
+
consumer obligations
+
smallness
```

Target architecture is normative and requires terminal human ratification.

### 4.4 Loyalty accrual

The transformation by which eligible player activity and applicable loyalty policy produce a durable loyalty entitlement / points result.

This term MUST NOT silently include:

- player-activity measurement;
- display projection;
- financial truth;
- reporting reconstruction;
- unrelated promotional mechanisms;
- downstream UI presentation.

### 4.5 Measurement fact

A fact derived from observed play / RatingSlip state that may legitimately be consumed by another bounded context.

Whether `theo` is such a fact is a question for this arc, not an assumption.

### 4.6 Authority

The location or bounded responsibility from which a meaning becomes canonical.

Authority is semantic ownership, not merely the place where code happens to execute.

### 4.7 Producer

A component that creates an authoritative domain fact.

A function that merely recalculates an already-owned meaning is not automatically a legitimate producer.

### 4.8 Consumer

A component that consumes an authoritative fact without independently redefining its meaning.

### 4.9 Re-derivation

Recomputing a meaning from lower-level inputs after another authority already owns that meaning.

Re-derivation is treated as suspicious unless explicitly justified by architecture.

### 4.10 Adjacent architecture

Only components whose responsibilities materially touch:

- RatingSlip / play measurement;
- theo or equivalent measurement;
- Loyalty policy application;
- loyalty ledger / durable accrual;
- propagation of accrued loyalty;
- direct downstream consumers of those facts.

"Adjacent" does not mean permission to redesign every neighboring domain.

---

## 5. Working Architectural Hypothesis

The following is a **hypothesis to test**, not a decision:

```text
player / rating activity
        ↓
measurement responsibility
        ↓
one canonical measurement fact
        ↓
Loyalty
        ↓
apply loyalty policy once
        ↓
one durable accrual fact
        ↓
propagation / projections
        ↓
consumers
```

The investigation should attempt to falsify, simplify, or refine this model.

It MUST NOT merely decorate it with existing implementation names.

---

## 6. Required Evidence Classes

The arc MUST keep three evidence classes separate.

### A. Governed intent

Examples:

- SGSL semantic mediation;
- Steward ruling;
- graph invariants;
- applicable ADRs;
- authority status;
- required controls;
- containment boundaries.

This answers:

> **What has the system already decided or constrained?**

### B. Implementation reality

Examples:

- actual SQL functions;
- TypeScript helpers;
- callers;
- ledger writes;
- RatingSlip close paths;
- projections;
- APIs;
- tests;
- outbox/event producers and consumers;
- downstream reporting and Player 360 use.

This answers:

> **What actually exists and depends on what?**

### C. Architectural judgment

Examples:

- proposed responsibility boundaries;
- proposed authoritative facts;
- proposed producer / consumer direction;
- removal or subordination of duplicate computations;
- retained versus eliminated representations.

This answers:

> **What should the architecture become?**

No artifact may silently promote Class B into Class C.

Existing code is not architecture by fiat.

---

## 7. Harness Role

The existing harness is used as an architectural-observation and reasoning substrate.

### 7.1 Steward

The Steward contributes:

- governing decisions;
- authority conflicts;
- containment;
- sibling hazards;
- required human judgment;
- evidence already accepted by the governance model.

The Steward does not choose the new architecture.

### 7.2 SGSL / organism graph

SGSL contributes machine-readable understanding of:

- responsibility;
- authority;
- seams;
- contradictions;
- invariants;
- control gaps;
- evidence anchors;
- downstream relationships where represented.

The graph MUST be compared against implementation reality.

Missing graph representation is itself evidence.

### 7.3 Repository reconnaissance

Repository analysis supplies:

- real producers;
- real consumers;
- computation duplication;
- persistence surfaces;
- transaction boundaries;
- timing;
- failure behaviour;
- hidden coupling;
- obsolete or unused paths.

Tools such as GitNexus may assist baseline dependency discovery.

Repository claims MUST ultimately be verified against the actual repository.

### 7.4 Domain expertise

Relevant expert skills analyze specific architectural concerns, including:

- split-brain authority;
- ledger / accrual semantics;
- transaction and propagation boundaries;
- idempotency;
- reporting / projection use;
- cross-context ownership.

Experts advise.

They do not ratify governance truth.

### 7.5 Lead Architect

The Lead Architect owns synthesis of the **target architecture proposal**.

The Lead Architect MUST consume:

- governed intent;
- SGSL findings;
- Steward containment;
- repository reconnaissance;
- domain-expert findings;
- known harness limitations.

The Lead Architect MUST NOT begin from the premise that existing `e3` sites define the architectural option space.

Its task is:

> **derive the smallest coherent architecture that satisfies the domain responsibility and governing constraints.**

### 7.6 Human authority

The human ratifies the final target architecture and any genuinely constitutional decisions that cannot lawfully or evidentially be derived by the harness.

The human is not expected to perform repository archaeology manually.

---

## 8. Governance and Human-Gate Rule

This arc intentionally minimizes synchronous human ratification.

The previous `e3` execution direction accumulated human gates, artifact approvals, and specification churn without addressing the underlying architectural failure.

The lesson is:

> **Human oversight is not a substitute for architectural understanding, and governance ceremony is not evidence of correctness.**

The investigation therefore operates under **bounded agency by default**.

### 8.1 Activities that do not require human approval

Within this FIB, agents MAY without separate human approval:

- investigate repository and graph reality;
- trace producers, consumers, dependencies, and failure paths;
- classify implementation surfaces;
- identify duplicated authority and re-derivation;
- challenge existing architectural assumptions;
- propose and revise responsibility boundaries;
- generate target-architecture candidates;
- discard weak candidates;
- recommend deletion, consolidation, or subordination of accidental implementation;
- identify stale, over-scoped, implementation-specific, or contradictory ADRs;
- revise working architectural documents;
- perform adversarial architectural review;
- correct their own findings when stronger evidence appears.

Investigation findings do **not** require human ratification merely because they are new.

Architectural proposals do **not** require human approval on every revision.

Intermediate artifacts are working evidence, not constitutional acts.

### 8.2 Assurance is not authority

The following should default to automated validation, independent review, or agent self-correction:

- repository-state verification;
- graph consistency;
- evidence completeness;
- evidence-anchor validity;
- ADR/reference consistency;
- architecture-review completeness;
- producer/consumer coverage;
- contradiction detection;
- schema and test validation;
- artifact formatting.

These MUST NOT become synchronous human stop gates merely because a document was produced.

### 8.3 Hard human gates

A human decision is required only when the arc proposes to:

1. **change constitutional semantic authority** for a material domain meaning;
2. **invent or select business policy** not already established by product intent or governance;
3. **materially expand scope** beyond Loyalty accrual and its necessary adjacent boundaries;
4. **change a system-wide boundary**, such as the financial model, propagation model, or another bounded context's constitutional responsibility;
5. **accept an unresolved architectural tradeoff** that available evidence cannot resolve;
6. **ratify the terminal target architecture** as the basis for subsequent implementation;
7. **authorize implementation or destructive migration** in a later arc.

No separate human gate exists merely for:

- reconnaissance completion;
- architecture candidate generation;
- working-document approval;
- adversarial review;
- evidence-package completeness;
- routine canonical-reference checks.

### 8.4 Terminal architectural gate

This FIB should normally culminate in **one primary synchronous human gate**:

> **Does the proposed target architecture accurately represent the intended Loyalty accrual system and may it become the authoritative architectural input to a later implementation / migration FIB?**

Possible outcomes:

- RATIFY;
- RETURN FOR REVISION with a bounded reason;
- REJECT because a stated architectural question remains unresolved.

Human attention is reserved for the decision, not for certifying every artifact that precedes it.

### 8.5 Operating principle

```text
INVESTIGATE FREELY
CHALLENGE FREELY
REVISE FREELY

AUTOMATE ASSURANCE

STOP ONLY AT REAL AUTHORITY BOUNDARIES

HUMAN ATTENTION IS SCARCE
USE IT FOR DECISIONS ONLY HUMANS SHOULD MAKE
```

---

## 9. Required Architectural Survey

Before proposing a target architecture, the arc MUST map at least:

### Upstream

- RatingSlip state and lifecycle;
- telemetry used by Loyalty;
- policy snapshot ownership;
- theo inputs;
- measurement timing;
- close / move / stale / abandoned paths.

### Accrual

- every current theo computation surface;
- every points computation surface;
- accrual RPCs / services;
- ledger writes;
- idempotency mechanisms;
- rounding behaviour;
- failure behaviour.

### Downstream

- loyalty balance derivation;
- projections;
- Player 360;
- dashboards;
- measurement / discrepancy queries;
- reporting;
- APIs;
- event / outbox consumers;
- other direct consumers of loyalty-accrual or theo-derived facts.

Each surface MUST be provisionally classified as one of:

```text
authoritative producer
subordinate computation
consumer
projection
control / verification surface
presentation-only surface
legacy / obsolete
unknown — requires adjudication
```

Classification remains provisional until target-architecture ratification.

---

## 10. Responsibility Derivation

The investigation MUST derive, rather than assume:

### RatingSlip / measurement responsibility

What meanings must become stable when a RatingSlip changes state?

### Loyalty responsibility

What inputs should Loyalty legitimately receive?

What meaning does Loyalty itself own?

### Ledger responsibility

What fact becomes durable and immutable?

### Propagation responsibility

What event, projection, or other representation legitimately communicates accrued loyalty downstream?

### Consumer responsibility

Which consumers need:

- raw measurement;
- theo;
- loyalty points;
- balance;
- provenance;
- or only presentation-ready projections?

A consumer MUST NOT receive lower-level inputs merely because those inputs make local recomputation convenient.

---

## 11. Complexity Reduction Test

For every proposed architectural element, ask:

1. Does this meaning already have an owner?
2. Why is this computation repeated?
3. Why does this representation exist?
4. Why must this consumer see this lower-level input?
5. Can one authoritative fact replace multiple synchronized representations?
6. Does reconciliation exist because two legitimate truths exist, or because authority was duplicated?
7. Is a control enforcing an invariant, or compensating for avoidable architecture?
8. Would removing this component make the architecture harder to understand or merely reduce historical compatibility?
9. Is new machinery necessary for the domain, or merely necessary to preserve accidental implementation shape?

Complexity is not retained merely because tooling has already been created to govern it.

---

## 12. Existing ADR Treatment

Existing Loyalty-related ADRs are inputs, not automatically retained architecture.

Each applicable decision MUST be classified:

```text
retain
retain with clarified scope
supersede in part
supersede
implementation-specific / no longer architectural
not relevant to target architecture
```

No ADR is deprecated solely because implementation has drifted.

No ADR is retained solely because implementation currently depends on it.

Where a proposed architecture conflicts with ratified governance, the conflict MUST be explicit and presented for human adjudication only if that conflict remains load-bearing in the final proposal.

---

## 13. `e3` Treatment

`e3` remains important evidence.

It is not the architecture.

The current split brain demonstrates that:

- authority was insufficiently explicit;
- implementation accumulated multiple computation sites;
- different timings / representations became observable;
- consumers formed around those representations.

The architecture derived by this FIB may:

- preserve `e3` with clarified semantics;
- redefine what fact crosses `e3`;
- split `e3` into clearer semantic edges;
- collapse part of `e3`;
- render one or more current computation sites obsolete.

No such outcome is assumed in advance.

The existing ADR-068 draft remains **unratified evidence of the superseded framing**.

It MUST NOT constrain the target architecture merely because its candidate analysis already exists.

---

## 14. Phase Structure

### Phase 0 — Close the previous direction

Record that the dual-swim-lane `e3` remediation experiment is fail-closed before bifurcation.

Preserve:

- its planning artifacts;
- HF-001 onward;
- governance-control findings;
- experimental events;
- the candidate ADR-068 draft as non-ratified evidence.

Do not emit the prior remediation `ExecutionIntent`.

No human gate is required beyond recording the closure unless closure itself changes constitutional authority.

---

### Phase 1 — System evidence map

Produce an evidence-backed map of the Loyalty accrual system:

```text
producers
→ transformations
→ persistence
→ propagation
→ consumers
```

Include:

- current authority conflicts;
- duplicated computations;
- duplicate representations;
- timing differences;
- failure postures;
- dependency paths.

This phase is reconnaissance.

It is supporting evidence, not the terminal result.

No human gate is required.

---

### Phase 2 — Responsibility model

Derive bounded responsibilities independent of implementation names.

Output:

- RatingSlip / measurement responsibility;
- Loyalty responsibility;
- ledger responsibility;
- propagation responsibility;
- consumer responsibilities;
- legitimate cross-context facts.

Iterate freely until the model is internally coherent and evidence-backed.

No human gate is required unless a hard-gate condition from §8.3 is encountered.

---

### Phase 3 — Target architecture candidates

The Lead Architect produces the smallest credible target architectures.

Candidates MUST be materially distinct responsibility models, not merely choices among current functions.

Each candidate includes:

- semantic ownership;
- producer / consumer direction;
- data and fact flow;
- transaction boundaries where architecturally significant;
- durable facts;
- propagation model;
- duplicated computations eliminated;
- representations eliminated or retained;
- required controls;
- ADR implications;
- high-level migration risk.

Candidates may be revised, combined, or discarded without human approval.

---

### Phase 4 — Adversarial architecture review

A fresh architectural review challenges each candidate for:

- hidden duplicated authority;
- unnecessary representations;
- cross-context re-derivation;
- missing consumers;
- transaction inconsistency;
- failure invisibility;
- replay / idempotency weakness;
- reporting regressions;
- policy leakage;
- accidental retention of historical implementation;
- unjustified new machinery;
- mismatch between proposed responsibility and actual system obligations.

The Lead Architect revises the preferred candidate in response.

This phase is assurance, not authority.

No human gate is required unless review exposes a hard-gate condition.

---

### Phase 5 — Produce terminal target architecture

The Lead Architect synthesizes the preferred architecture into the **primary terminal artifact**:

# Target Loyalty Accrual Architecture

It MUST state:

- the responsibility of each participating bounded context;
- the authoritative meaning owned by each;
- the exact facts crossing context boundaries;
- the canonical accrual flow;
- the durable loyalty fact;
- the propagation model;
- downstream consumer expectations;
- current implementations to retain;
- current implementations to subordinate;
- current implementations expected to disappear;
- required controls;
- ADR impacts;
- unresolved architectural risks, if any;
- the bounded migration boundary.

This artifact is normative architecture.

It is not an implementation plan.

---

### Phase 6 — Terminal Architecture Gate

The human reviews the target architecture.

The required decision is:

> **Ratify this target architecture as the authoritative basis for a subsequent implementation / migration FIB?**

If returned for revision, the reason MUST identify an architectural deficiency or unresolved authority question.

The process then returns only to the necessary prior phase.

Ratification closes this architecture-discovery arc.

---

## 15. Required Outputs

### 15.1 Primary terminal artifact

**Target Loyalty Accrual Architecture**

This is the desired result of the FIB.

It MUST be sufficiently complete that a later implementation arc does not have to rediscover:

- domain responsibility;
- semantic ownership;
- cross-context facts;
- consumer direction;
- durable accrual semantics;
- architectural controls.

### 15.2 Supporting evidence

The following support the terminal artifact:

#### Current-state architecture map

A factual view of present implementation and governance.

#### Responsibility model

A semantic definition of:

- measurement;
- Loyalty;
- durable accrual;
- propagation;
- consumption.

#### Complexity / duplication register

Every discovered duplicated computation, representation, re-derivation, or accidental authority site.

#### ADR disposition matrix

For each applicable ADR:

- retained;
- clarified;
- partially superseded;
- superseded;
- unaffected.

#### Migration boundary

A high-level list of changes required to move current reality toward the target.

This is **not** an EXEC, migration specification, or implementation plan.

#### Harness findings

Preserve where SGSL / Steward / graph:

- materially improved holistic understanding;
- lacked implementation coverage;
- over-constrained reasoning;
- preserved stale semantics;
- required manual architectural synthesis;
- created unnecessary ceremony.

---

## 16. Definition of Done

This FIB is complete only when:

### 16.1 Understanding

- Loyalty accrual can be explained end-to-end without implementation archaeology;
- current producers and consumers are mapped;
- duplicated authority is identified;
- timing and persistence boundaries are explicit.

### 16.2 Architecture

- RatingSlip and Loyalty responsibilities are unambiguous;
- legitimate cross-context facts are explicit;
- exactly one authority exists for each material meaning;
- downstream consumers have explicit authoritative sources;
- unnecessary re-derivation is identified for removal or justified explicitly;
- durable accrual and propagation are distinguished from presentation;
- the target architecture is simpler to explain than the implementation topology that produced the split brain.

### 16.3 Terminal artifact

- one coherent Target Loyalty Accrual Architecture exists;
- it incorporates the relevant evidence;
- it clearly distinguishes retained architecture from historical accident;
- it identifies the bounded migration boundary;
- it is sufficiently complete to become the architectural input to a later implementation FIB.

The arc MUST NOT close with reconnaissance alone.

### 16.4 Governance

- target architecture is distinguished from current implementation;
- ADR conflicts are explicit;
- no historical artifact is silently treated as target architecture;
- human authority is exercised only where a real authority boundary exists;
- the terminal target architecture has received the final architectural disposition.

### 16.5 Smallness

The terminal review MUST answer:

> **Did the target architecture become simpler than the implementation topology that produced the split brain?**

If the proposed target requires more authority sites, more representations, more reconciliation paths, or more governance machinery merely to preserve current implementation shape, it MUST be challenged before ratification.

---

## 17. Non-Goals

This FIB does NOT authorize:

- implementation remediation;
- migrations;
- code deletion;
- graph mutation;
- Lane 3;
- a new execution harness;
- Loyalty feature expansion;
- rewards / promotions redesign;
- generalized event architecture;
- generalized financial redesign;
- preserving existing `e3` topology by default;
- selecting an implementation site merely because it already exists;
- producing an EXEC specification;
- creating human gates for ordinary investigation or assurance artifacts.

---

## 18. Stop Conditions

The arc MUST stop for human adjudication only if it:

- cannot distinguish governed intent from implementation accident;
- discovers two genuinely different meanings currently sharing one label;
- requires redefining Loyalty beyond accrual to continue;
- requires changing financial-system boundaries;
- requires a new system-wide propagation architecture;
- discovers a consumer whose correctness depends on contradictory meanings;
- cannot derive a coherent owner for a material semantic fact;
- requires inventing business policy not present in governance or product intent;
- requires a constitutional authority change before architecture analysis can continue.

A failed candidate is not a reason to stop.

A contradictory finding is not a reason to stop.

An incomplete recon artifact is not a reason to stop.

The harness should investigate, revise, and recover autonomously until an actual authority boundary is encountered.

Failure to derive a target architecture is admissible.

Inventing one without evidence is not.

---

## 19. North Star

The north star is not:

> fix `e3`.

It is:

> **recover a simple architectural model in which Loyalty accrual has clear responsibility, one authority per meaning, durable results, and explicit propagation to consumers.**

`e3` is proving evidence for why this work is necessary.

The organism graph, Steward, SGSL, domain expertise, and Lead Architect succeed only if their broader system view helps reduce accidental complexity rather than merely govern that complexity more elaborately.

---

## 20. Compact Operating Rule

```text
OBSERVE THE WHOLE SYSTEM

SEPARATE:
    what governance says
    what implementation does
    what architecture should become

INVESTIGATE FREELY
CHALLENGE FREELY
REVISE FREELY

DERIVE RESPONSIBILITIES

MINIMIZE:
    authority sites
    re-derivation
    representations
    reconciliation machinery
    governance ceremony

AUTOMATE ASSURANCE

STOP ONLY AT REAL AUTHORITY BOUNDARIES

PRODUCE THE TARGET ARCHITECTURE

HUMAN RATIFIES THE TARGET

ONLY THEN REMEDIATE
```