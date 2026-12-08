# CONTEXT RESTORATION --- Semantic-Integrity Harness Upgrade and e3 Remediation Mental Map

**Status:** CONTEXT RESTORATION / DIRECTION CHECKPOINT\
**Date:** 2026-09-28\
**Scope:** d3lt Phase 6, e3 failure forensics, semantic-integrity
harness upgrade, and Loyalty stabilization\
**Purpose:** Preserve a durable high-level mental map of the undertaking
and prevent context rot, semantic regression, and accidental expansion
of the harness into a substitute product objective.

------------------------------------------------------------------------

## 0. Executive checkpoint

Phase 6 / e3 exposed **two orthogonal problems**:

1.  **Domain/remediation problem:** Loyalty and adjacent contexts
    contain semantic and authority fractures that must be remediated
    before stabilization is complete.
2.  **Development-system problem:** the existing governance/harness
    machinery failed to expose those fractures early enough and allowed
    a locally coherent but semantically wrong premise to propagate into
    governance and implementation.

The initial response expanded toward global semantic standardization:
induct services into SRL, complete the ontology, represent it as a
graph, and potentially use GraphRAG as an application-wide knowledge
substrate.

That direction contained a valid insight --- agents need
machine-accessible architectural and semantic context --- but
overreached toward **global semantic closure**.

The conventional SDLC comparison corrected the objective:

> Large software systems do not eliminate semantic plurality. They make
> partial knowledge safe through bounded contexts, ownership, contracts,
> types, tests, review, CI, escalation, history, and incremental
> integration.

Therefore the harness upgrade is now narrowed:

> **Make existing semantic authority machine-usable enough to compare
> against independently observed implementation reality; preserve
> unknowns and contradictions honestly; allow the harness to propose but
> not ratify correspondence; and bind only the minimum controls required
> to prevent the known e3 failure class from silently propagating.**

D-11 is resolved under this model. D-12 is the immediate remaining
evidence question. Once the bounded harness proves it can rediscover the
known e3 failure class and enforce the required minimum controls, the
primary arc returns to Phase 6 and Loyalty stabilization.

GraphRAG and broader semantic infrastructure remain possible later
augmentations. They are **not prerequisites** for resuming the product
work.

------------------------------------------------------------------------

# 1. North star: the product objective never changed

``` text
d3lt
 │
 └── Loyalty stabilization
       │
       └── Phase 6
             │
             └── e3 exemplar
```

The semantic-integrity harness exists because e3 demonstrated a weakness
in the development system.

It is **supporting infrastructure**, not the new product objective.

Any harness work that cannot identify how it makes the Phase-6 path
safer must justify why it belongs on the current critical path.

------------------------------------------------------------------------

# 2. What e3 taught us

The earlier development model was approximately:

``` text
SIGP
 ↓
normalize semantics
 ↓
SRL
 ↓
governed vocabulary
 ↓
vertical exemplar
 ↓
implementation
```

This was directionally sound. Earlier financial-system work had already
shown that overloaded vocabulary causes architectural mistakes and that
propagation mechanics must not collapse semantic authority.

The exemplar doctrine likewise correctly established:

> **Collapse vertically before expanding horizontally.**

Its purpose was to stop discovery loops and force a small real
end-to-end proof before horizontal expansion.

## The limit exposed by e3

The Loyalty seam was not semantically self-contained. It overlapped or
depended upon Loyalty, Rating Slip, Visit, financial semantics,
accrual/theo semantics, and neighboring authority sites.

Therefore:

> **A vertical exemplar can bound implementation work without
> necessarily bounding the semantic universe required by that
> implementation.**

The vertical exemplar doctrine did not become invalid. Its precondition
became clearer: cross-context semantic fractures must either be
sufficiently understood or explicitly represented as
unresolved/contained before the exemplar hardens them into
implementation.

------------------------------------------------------------------------

# 3. Initial response: valid insight, excessive conclusion

The failure investigation naturally expanded:

``` text
Loyalty seam ambiguity
        ↓
adjacent-context ambiguity
        ↓
orthogonal semantic fractures
        ↓
SRL coverage concern
        ↓
ontology completeness concern
        ↓
machine-accessible representation
        ↓
knowledge graph
        ↓
GraphRAG / advanced retrieval
```

The valid insight was that agents do not naturally possess the ambient
architectural context, social memory, and ownership awareness
accumulated by experienced human engineers.

The excessive conclusion was that d3lt therefore needed a sufficiently
complete standardized semantic universe before agents could safely
operate.

That risks an unbounded Tower-of-Babel problem. Every attempt to
eliminate ambiguity can create additional distinctions, vocabulary,
precedence questions, and governance artifacts. The governance system
can then reproduce the same semantic drift it was built to eliminate.

------------------------------------------------------------------------

# 4. Conventional SDLC correction

Conventional development does not require every engineer to share one
complete mental model.

It makes partial knowledge safe through a distributed error-correction
system:

  ---------------------------------------------------------------------------
  Conventional mechanism  Function                Harness analogue
  ----------------------- ----------------------- ---------------------------
  Bounded context         Stabilizes meaning      Context-qualified semantic
                          locally                 declaration

  Domain/code ownership   Identifies who may      Declared authority / human
                          decide                  decision boundary

  API/interface/schema    Limits required         Boundary contract /
                          neighboring knowledge   role-scoped semantic use

  Static analysis         Reports physical        Observed mechanism graph
                          implementation behavior 

  Type system             Makes invalid states    Predicate firewall / typed
                          difficult/impossible    integrity rules

  Code review             Adds contextual         Human semantic
                          judgment                review/promotion

  Tests                   Preserve executable     Deterministic integrity
                          invariants              predicates

  CI/protected            Makes selected rules    Bound non-bypassable
  integration             unavoidable             controls

  Escalation              Resolves questions      `human_decision_required`
                          beyond local authority  

  ADR/history             Preserves why           Ratified governance
                                                  evidence

  Small change sets       Bound reasoning and     Failure-driven incremental
                          blast radius            harness growth
  ---------------------------------------------------------------------------

The governing lesson is:

> **Require only enough shared semantic precision to make the current
> boundary and change safe.**

Not global semantic closure.

------------------------------------------------------------------------

# 5. Revised semantic-governance model

The target is boundary integrity:

``` text
meaning is authoritative in a context
              │
              ├── ownership is explicit
              ├── cross-context use is explicit where required
              ├── implementation behavior is independently observable
              └── uncertainty cannot silently become authority
```

The same term may legitimately carry different meanings in different
contexts.

> **The primary hazard is unmarked semantic boundary crossing, not
> polysemy itself.**

The tractable engineering question becomes:

**Who owns this meaning here, how is it consumed there, what does the
code actually do, and does the crossing match the declared boundary?**

------------------------------------------------------------------------

# 6. Current harness mental model

``` text
                  EXISTING GOVERNANCE
                         │
                 "what d3lt means"
                         │
            ┌────────────┴────────────┐
            │                         │
          SRL                 constitutional
     declarations             authored meanings
            │                         │
            └──────────┬──────────────┘
                       │
                semantic authority
                       │
═══════════════════════╪═══════════════════════
                       │
                HARNESS BOUNDARY
                       │
                       ▼
             observed mechanism graph
                       │
                "what code does"
                       │
                       ▼
              candidate/proposed
                correspondence
                       │
                HUMAN BOUNDARY
═══════════════════════╪═══════════════════════
                       │
                       ▼
               existing governance
                  ratification
```

The harness authors no new semantic truth.

-   declaration/constitutional sources may express semantic authority;
-   observed mechanism may express implementation facts;
-   proposal/binding evidence may suggest correspondence;
-   humans/existing governance ratify semantic authority.

------------------------------------------------------------------------

# 7. The observed mechanism graph

The mechanism graph remains legitimate and useful:

``` text
function A ──writes────> table B
function A ──calls─────> function C
RPC X ──────invokes────> function A
event Y ────consumed_by> consumer Z
column P ───defined_in─> relation Q
```

Its strength is intentional semantic limitation.

It can report:

> six sites write `loyalty_ledger`.

It must not infer:

> six sites author Loyalty points.

That second statement is a semantic-authority claim.

This is the **predicate firewall**: the observed plane should be
structurally incapable of expressing predicates such as `authors`,
`owns`, or `means`.

The graph is therefore an independently regenerated **observed mechanism
graph**, not the complete ontology of d3lt.

------------------------------------------------------------------------

# 8. What happened to the ontology idea

`Ontology` became overloaded during the arc, referring variously to a
complete semantic representation, the declaration corpus, the SIGP
discovery process, and the observed node/edge schema.

Current direction:

-   semantic meaning remains in ratified declaration/governance sources;
-   observed implementation uses a typed mechanism schema;
-   the two are not collapsed into one authority-bearing graph;
-   correspondence is explicit and human-governed where semantic
    judgment is required.

A richer knowledge substrate may emerge later. It need not be completed
before Phase 6 resumes.

------------------------------------------------------------------------

# 9. D-11: resolved by subtraction

**Human ruling: Option C.**

``` text
observed evidence
      ↓
CANDIDATE
      ↓
PROPOSED
      ↓
════════════════════
   HUMAN BOUNDARY
════════════════════
      ↓
existing constitutional
ratification process
```

Consequences:

-   realization evidence remains non-authoritative;
-   the harness may terminate at `PROPOSED`;
-   it cannot express or perform ratified authority;
-   no harness promotion engine is required;
-   no constitutional mutation machinery is required;
-   no duplicate ratified-authority vocabulary is introduced.

D-11 narrowed the FIB rather than expanding it.

> **Tooling supplies evidence. Existing ownership/governance decides
> authority.**

------------------------------------------------------------------------

# 10. D-12: current immediate question

D-12 asks whether the declaration plane includes constitutional
`authored_meanings`, and what happens if SRL and the constitution
disagree about an author.

``` text
             DECLARATION AUTHORITY

          SRL              Constitution
           │                    │
           │             authored_meanings
           │                    │
           └───────── ? ────────┘
```

Both appear ratified. What is not yet established is whether their
populated claims are agreement, contradiction, different scope,
different grain, duplicate representation, or non-overlapping.

An evidence pass is underway.

Its purpose is narrow:

> **Determine the minimum rule necessary for Phase 6 to classify
> declared/undeclared semantic authority without inventing precedence.**

If populated evidence shows no actual collision, no universal precedence
rule may be necessary.

------------------------------------------------------------------------

# 11. Two orthogonal arcs

## Arc A --- Semantic-integrity harness upgrade

``` text
e3 failure
   ↓
why did governance fail to expose it?
   ↓
semantic-integrity capability gap
   ↓
minimum harness improvement
   ↓
blind failure rediscovery
   ↓
minimum bound control
```

Purpose: improve the development system so the known failure class
becomes visible earlier and cannot silently propagate.

## Arc B --- e3 / Loyalty remediation

``` text
known e3 fractures
   ↓
blast-radius understanding
   ↓
semantic/authority correction
   ↓
implementation remediation
   ↓
Phase 6 completion
   ↓
Loyalty stabilization
```

Purpose: fix the actual application.

These arcs inform one another but are not the same workstream.

------------------------------------------------------------------------

# 12. Rendezvous point

``` text
             HARNESS ARC
                  │
                  │ must independently
                  │ rediscover
                  ▼
           KNOWN e3 FAILURES
                  ▲
                  │ actual defects
                  │ to remediate
                  │
          LOYALTY / e3 ARC
```

The harness is sufficient when it can retrieve necessary semantic
authority, observe relevant mechanism independently, preserve unknowns,
expose required gaps/correspondence, rediscover the known failure class,
and make the minimum required control non-bypassable.

It does not need to understand the entire application first.

------------------------------------------------------------------------

# 13. Revised FIB position

Incorrect trajectory:

``` text
e3
 ↓
complete semantic standardization
 ↓
complete ontology
 ↓
knowledge graph
 ↓
GraphRAG
 ↓
whole-application semantic substrate
 ↓
eventually Phase 6
```

Corrected trajectory:

``` text
D-12 evidence
      ↓
minimum necessary human ruling
      ↓
D-11 / D-12 ratification
      ↓
bounded FIB
      ↓
minimum harness upgrade
      ↓
blind e3 failure proof
      ↓
resume Phase 6
      ↓
Loyalty stabilization
```

The FIB should not mean "build the semantic substrate for d3lt."

Its bounded target is:

> **Build the minimum semantic-integrity harness required to
> independently rediscover the known Phase-6 failure class, preserve
> unresolved semantics honestly, and bind the minimum controls necessary
> for safe progression.**

------------------------------------------------------------------------

# 14. SIGP and SRL after the correction

## SIGP

Not: normalize all relevant semantics until ambiguity disappears.

Instead:

> **Detect semantic fractures relevant to the current change and either
> resolve them or register/contain them explicitly before implementation
> hardens them.**

## SRL

Not: become the universal dictionary of d3lt.

Instead:

> **Provide governed, machine-consumable semantic declarations where
> explicit meaning, authority, or boundary semantics are required to
> make development safe.**

Physical mechanism belongs to the observed plane.

------------------------------------------------------------------------

# 15. SGSL / EXEC-096 machinery

Earlier SGSL/Lane-1 work remains relevant.

Semantic mediation was already converging on:

> **brief, but do not decide.**

The harness may assemble existing semantic authority, observed
implementation facts, and correspondence/gap evidence into a bounded
mediation result while preserving judgment and ratification outside the
machine-produced observation layer.

The earlier machinery was not wasted; its role is now better bounded.

------------------------------------------------------------------------

# 16. GraphRAG disposition

GraphRAG is **deferred, not rejected**.

Later, sufficiently populated and trustworthy graph structures may
support architectural retrieval, blast-radius analysis, dependency
exploration, cross-context discovery, agent context construction, and
mitigation of lost-in-the-middle effects.

But GraphRAG answers:

> What relevant knowledge should be retrieved and connected?

It does not answer:

> Which semantic claim is authoritative?

Dependency order:

``` text
authority integrity
       ↓
mechanism visibility
       ↓
reliable correspondence / explicit gaps
       ↓
sufficient population
       ↓
GraphRAG if justified
```

------------------------------------------------------------------------

# 17. Regression-prevention compass

Every proposed capability, schema element, review, node type, edge type,
decision, or workstream must answer:

> **Is this required to make a known Phase-6 failure mechanically
> visible, preserve an honest unknown, or make a required integrity
> control non-bypassable?**

If **yes**:

-   resolve only the minimum semantics required;
-   build the smallest representation capable of naming the failure;
-   prove it against the known failure;
-   bind the control where required.

If **no**:

-   record it if useful;
-   defer it;
-   do not enlarge the current FIB;
-   do not keep Loyalty stabilization hostage to it.

------------------------------------------------------------------------

# 18. Architecture-reopening threshold

A newly discovered ambiguity does **not** automatically authorize
another architecture cycle.

Reopen architecture only if:

1.  a required Phase-6 failure is unrepresentable;
2.  authority ambiguity prevents identification of the responsible
    decision owner;
3.  the current model structurally forces observation to masquerade as
    semantic authority;
4.  a required control cannot be bound;
5.  the next bounded work cannot be specified without inventing meaning.

Otherwise:

> **Represent the ambiguity honestly and continue.**

This is the termination rule for recursive semantic analysis.

------------------------------------------------------------------------

# 19. Failure-driven growth rule

Use:

``` text
known failure
    ↓
smallest representation capable of naming it
    ↓
smallest deterministic predicate capable of detecting it
    ↓
explicit unknown / human boundary
    ↓
bound control where unsafe progression must stop
    ↓
blind proof
    ↓
return to product work
```

Avoid:

``` text
model the whole application
    ↓
complete the semantic substrate
    ↓
resolve every ambiguity
    ↓
eventually return to product work
```

The latter has no reliable termination condition.

------------------------------------------------------------------------

# 20. Overall mental map

``` text
                           d3lt PRODUCT
                                │
                      LOYALTY STABILIZATION
                                │
                             PHASE 6
                                │
                            e3 FAILURE
                           /                                    /                                     ▼              ▼
               HARNESS FAILURE      DOMAIN FAILURE
                     │                  │
         "why wasn't this caught?"   "what is broken?"
                     │                  │
                     ▼                  │
         semantic-integrity gap         │
                     │                  │
          initial overreaction          │
       "standardize semantics"          │
                     │                  │
            ontology / KG idea          │
                     │                  │
                     ▼                  │
         CONVENTIONAL SDLC LESSON       │
                     │                  │
       bounded meaning + ownership      │
       + contracts + tests + gates      │
                     │                  │
                     ▼                  │
          NARROWED HARNESS MODEL        │
                     │                  │
        ┌────────────┼────────────┐     │
        │            │            │     │
   declaration   observation   proposal │
    authority     mechanism     only    │
    existing        graph               │
        │            │            │     │
        └────────────┴────────────┘     │
                     │                  │
            mediation + control         │
                     │                  │
                     ▼                  │
            BLIND e3 PROOF ◄────────────┘
                     │
                     ▼
               HARNESS SUFFICIENT
                     │
                     ▼
                RESUME PHASE 6
                     │
                     ▼
             LOYALTY REMEDIATION
```

------------------------------------------------------------------------

# 21. Current cursor

## Resolved

-   Harness work is subordinate to Phase-6/Loyalty stabilization.
-   Global semantic closure is not the objective.
-   Semantic plurality is expected.
-   Boundary integrity is the primary concern.
-   Semantic authority and observed mechanism remain separate planes.
-   The observed graph cannot infer semantic authority.
-   Human judgment remains explicit where evidence cannot decide.
-   D-11 is resolved: **Option C**.
-   Harness v0 may terminate realization evidence at `PROPOSED`.
-   Existing constitutional governance owns ratification.
-   GraphRAG is downstream/deferred.
-   Harness growth is failure-driven and bounded by Phase-6 need.

## In progress

-   **D-12 evidence pass** --- determine the actual relationship between
    SRL authorship declarations and constitutional `authored_meanings`,
    including whether a real populated conflict exists.

## Next

1.  Review D-12 evidence.
2.  Make the minimum human D-12 ruling required by evidence.
3.  Record D-11/D-12 ratification.
4.  Draft the bounded FIB.
5.  Implement only the minimum semantic-integrity harness required by
    the known failure corpus.
6.  Run the blind e3 proof.
7.  Bind the minimum required control(s).
8.  Resume Phase 6.
9.  Return primary attention to Loyalty stabilization.

------------------------------------------------------------------------

# 22. Context-restoration paragraph

> **Phase-6/e3 exposed two orthogonal problems: Loyalty itself contains
> semantic/authority fractures, and the development harness failed to
> surface them before they propagated into governance and
> implementation. The initial response overreached toward globally
> standardizing d3lt semantics and constructing a comprehensive
> ontology/knowledge substrate. The conventional SDLC model corrected
> that direction: large systems survive semantic plurality through
> bounded contexts, ownership, contracts, executable invariants, review
> and escalation --- not global semantic closure. The harness upgrade is
> therefore narrowed to making existing semantic authority
> machine-usable enough to compare against an independently extracted
> observed mechanism graph, preserving unknowns and gaps rather than
> inventing meaning, proposing but not ratifying correspondence, and
> binding the minimum non-bypassable controls required to rediscover the
> known e3 failure class. D-11 has closed on that basis; D-12 is the
> remaining immediate evidence question. Once the bounded harness proves
> the known failure class, the main arc returns to Phase 6 and Loyalty
> stabilization. GraphRAG and broader semantic infrastructure remain
> possible downstream augmentations, not prerequisites.**

------------------------------------------------------------------------

# 23. Governing checkpoint

The undertaking should be recoverable from three statements:

> **1. The product problem and the harness problem are orthogonal. Fix
> both, but do not collapse them into one program.**

> **2. The harness does not need to eliminate ambiguity; it needs to
> stop unacknowledged ambiguity from becoming authority and propagating
> across boundaries.**

> **3. Build only enough harness to prove the known failure class and
> make the required controls unavoidable, then return to Phase 6 and
> Loyalty stabilization.**

These statements are the current compass.
