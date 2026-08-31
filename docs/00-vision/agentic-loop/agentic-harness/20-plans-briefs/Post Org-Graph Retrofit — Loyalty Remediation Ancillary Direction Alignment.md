# Post Org-Graph Retrofit — Loyalty Remediation Ancillary Direction Alignment

## Status

**Ancillary direction alignment**  
**Applies to:** Loyalty remediation / RS→Loyalty accrual fracture (`e3`)  
**Purpose:** Augment the already-formulated Loyalty remediation strategy with the capabilities and constraints introduced by the post-PRD-094 Constitutional Graph Steward retrofit.

---

## 1. Context

The Loyalty remediation direction predates the org-graph governance retrofit. Its underlying objective has not changed: collapse the RS→Loyalty theo/accrual split-brain, establish one canonical meaning, remove the competing computation path, and restore a coherent downstream loyalty model.

PRD-094 does **not** replace that strategy and did not remediate the fracture. Its contribution is different: it adds a governance and evidence layer capable of describing the seam more truthfully before remediation begins.

The post-retrofit governance ruling now establishes that:

- ADR-039 governs the seam but remains `approved_conditional`, not fully `accepted`;
- `rpc_close_rating_slip` implements the materialized-theo posture;
- `mint_points_rpc` bypasses that posture by recomputing theo from snapshot state;
- the key remediation controls remain unbound in implementation evidence;
- the conflict itself is ratified as an observation;
- authority remains **contested**;
- `authoritative_site` remains `null`;
- the Steward therefore routes the next legitimate act to an ADR rather than selecting an owner itself.

The retrofit therefore changes **how remediation should be entered**, not the fact that remediation is required.

---

## 2. Directional Adjustment

The original Loyalty remediation strategy should remain the base remediation direction.

The org-graph retrofit adds an **ancillary pre-remediation discipline**:

> Before changing the fractured implementation, establish the unresolved authority decision, derive the implementation blast radius around the competing sites, and use that combined governance + implementation map to bound the remediation slice.

This is an augmentation, not a restart.

The Steward contributes the constitutional view:

```text
What meaning is fractured?
Which decisions govern it?
What is their real lifecycle?
Where is implementation conformant?
Where is it bypassed?
Which controls are absent?
Is authority actually settled?
```

A code-structure tool such as GitNexus can contribute the complementary implementation-reality view:

```text
What calls each competing implementation?
What does each implementation call?
Which DTOs, services, events, projections, tests,
and operator surfaces consume the affected meaning?
What indirect consumers sit downstream?
What would likely break if either site is removed or demoted?
```

These two views must remain distinct.

Implementation topology is evidence of **what exists**.  
It is not evidence of **what owns the meaning**.

The constitutional graph remains the governance authority; implementation analysis is an observation input used to safely execute the eventual human decision.

---

## 3. Revised Loyalty Remediation Entry Sequence

The post-retrofit direction should therefore proceed in the following order:

### A. Resolve the constitutional question

Use the current governance ruling as the starting point.

The Steward has already established that further investigation is permissible but insufficient to resolve the core problem: observation is already ratified, while authority remains contested. The ruling selected an ADR because only a human decision can establish which site owns the theo/accrual meaning.

The next governance act is therefore an authority-resolution ADR that either:

- ratifies one observed site as authoritative; or
- supersedes the existing decision structure with a different explicit ownership model.

The Steward must not infer this decision from current code shape, call volume, historical precedence, or convenience.

---

### B. Derive the implementation reality map

Before implementation remediation begins, derive the structural neighborhood around both competing sites.

This is where GitNexus or an equivalent code-graph capability becomes valuable.

The purpose is not repository-wide archaeology. It is a bounded dependency cone around the known fracture:

```text
                 upstream inputs
                      │
                      ▼
              theo/accrual meaning
                 /           \
                /             \
     observed site A       observed site B
          │                    │
          ▼                    ▼
   direct consumers       direct consumers
          │                    │
          └───────┬────────────┘
                  ▼
          indirect consumers
          events / DTOs / UI
          projections / tests
```

The map should identify:

- direct callers and callees;
- indirect dependency chains;
- shared helpers;
- event/outbox dependencies;
- DTO and API propagation;
- projection/read-model consumers;
- operator-visible surfaces;
- tests encoding existing semantics;
- possible third implementations or recomputation sites not currently represented in the constitutional graph.

Any newly discovered implementation site is an **observation**, not automatically a new authority candidate. Its semantic relevance must first be established before governance state changes.

---

## 4. Blast-Radius Assessment Becomes a Required Remediation Input

The remediation must not optimize for zero breakage.

Some breakage is expected and legitimate when a downstream consumer currently depends on the wrong side of a split-brain.

The requirement is instead:

> **Breakage must be anticipated, classified, and contained.**

Every reachable dependency should therefore receive one remediation disposition:

```text
must_change
must_verify
expected_breakage
must_not_change
unknown_requires_investigation
```

This creates a practical **Remediation Impact Map**.

### `must_change`

A dependency structurally relies on the non-authoritative computation or would otherwise preserve the split-brain after remediation.

### `must_verify`

The dependency may remain unchanged, but its behavior must be proven against the newly authoritative meaning.

### `expected_breakage`

Existing tests, DTO assumptions, UI values, or derived behavior that are expected to change because they encode the fractured semantics.

These failures are acceptable when explicitly predicted and reconciled.

### `must_not_change`

Reachable implementation that is adjacent in the code graph but semantically outside the remediation slice.

Unexpected change here indicates scope leakage.

### `unknown_requires_investigation`

A dependency is structurally connected but its semantic relationship cannot yet be classified safely.

It must be investigated rather than silently pulled into the remediation.

---

## 5. Containment Principle

The code graph will generally reveal a larger reachable surface than the remediation should modify.

Therefore:

```text
implementation reachability
          ∩
governed remediation intent
          =
permitted remediation surface
```

Reachability alone does not authorize work.

This is the practical defense against the butterfly effect.

The remediation slice should disturb the **smallest complete dependency set necessary to make the authority decision true in running code**, while explicitly protecting adjacent application behavior.

A useful governing question is:

> What is the minimum dependency cone that must change for the competing meaning to collapse into one authority without silently damaging unrelated application behavior?

This aligns with the broader exemplar discipline already used successfully in the system: prove the full affected vertical path rather than expanding horizontally into every nearby concern.

---

## 6. Role of the Steward During Remediation

The Steward should remain a control-plane participant, not become the remediation agent.

Its useful role can span three moments.

### Before remediation

It establishes:

- known fracture;
- governing decisions;
- lifecycle truth;
- implementation posture;
- control gaps;
- authority status;
- lawful next governance action.

### During remediation planning

Its output is combined with the implementation blast-radius map to form the bounded remediation scope.

The Steward does **not** decide which dependencies should be rewritten merely because they are structurally connected.

### After remediation

Re-run the governance check and ask:

> Did the human authority decision actually become true in implementation?

This is the most important post-PRD-094 capability. The retrofit was specifically designed to distinguish a decision that exists from one that is implemented, partially implemented, or bypassed.

The intended lifecycle becomes:

```text
fracture observed
      ↓
governance ruling
      ↓
human authority ADR
      ↓
implementation reality + blast-radius map
      ↓
contained remediation PRD / EXEC
      ↓
implementation
      ↓
post-remediation steward ruling
      ↓
decision-to-code conformance demonstrated
```

---

## 7. What This Direction Does Not Authorize

This alignment must not be treated as permission to generalize the Steward.

PRD-094 explicitly stopped at one seam. Multi-fracture validation, CI enforcement, automatic drift detection, generalized governance validation, and autonomous graph mutation remain separately gated future work.

Likewise, introducing GitNexus does not imply:

- merging the code graph into the constitutional graph;
- deriving authority from implementation topology;
- automatically adding discovered symbols as governance facts;
- allowing dependency analysis to expand remediation scope;
- letting the Steward mutate code or governance artifacts.

The constitutional model and implementation-reality model should remain separate evidence planes.

---

## 8. Practical Outcome for the Loyalty Exemplar

The Loyalty exemplar can now serve a second purpose.

PRD-094 used it to prove that the Steward could recognize an unresolved fracture without fabricating authority.

The remediation can now test whether that same governance machinery materially improves **safe repair**.

The experiment is:

> Can the system move from a ratified fracture, through an explicit authority decision, into a blast-radius-aware remediation slice, and then mechanically demonstrate that implementation now conforms to the decision without causing uncontrolled downstream damage?

If successful, this would establish a much stronger prototype claim than the retrofit alone:

> The graph is not merely institutional memory and the Steward is not merely a reviewer. Together with an implementation-reality map, they can bound a real architectural remediation from diagnosis through closure while preserving explicit control over downstream impact.

That is the post-org-graph retrofit augmentation to the existing Loyalty remediation strategy.