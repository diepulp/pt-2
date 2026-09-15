# Addendum — Emergent Architecture Gate + Harness Field-Test Efficacy

**Applies to:** `FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` (ratified 2026-09-14)  
**Status:** RATIFIED 2026-09-14 (H-0) with the main FIB, including the consistency patch at §2.4 and §3.1. Prior status: PROVISIONAL ADDENDUM.  
**Purpose:** Add two bounded obligations to the dual-swim-lane experiment without expanding it into a broader architecture program.

---

## 1. Intent

The upcoming `e3` remediation is simultaneously:

1. the test vehicle for comparing detailed EXEC machinery against a thinner execution contract; and
2. the **first real field use** of the completed Lane 1 + Lane 2 harness against an actual remediation problem.

Two additional obligations therefore apply:

- emerging architectural dependencies must be surfaced through a human-ratified gate rather than silently absorbed into execution scope;
- harness behavior must be observed and preserved as empirical evidence during the remediation.

These obligations are observational and adjudicative first.

They do **not** automatically authorize new architecture implementation.

---

# 2. Emergent Architecture Gate

## 2.1 Trigger

A swim lane MUST stop and raise an **Emergent Architecture Gate** when reconnaissance or implementation reveals that correct `e3` remediation materially depends on an architectural capability, invariant, or infrastructure posture that is:

- unresolved;
- inconsistent with current canon;
- materially degraded from its intended exemplar;
- outside the lane's granted execution contract;
- or too broad to absorb safely as an incidental implementation detail.

Examples include, but are not limited to:

- transactional outbox conformance;
- TIA exemplar conformance;
- event propagation posture;
- authoring parity;
- replay/idempotency requirements;
- graph mutation authority;
- execution-runtime assumptions;
- infrastructure whose remediation would materially widen the `e3` slice.

---

## 2.2 Required Gate Record

The lane MUST surface:

- the architectural issue discovered;
- the evidence supporting the finding;
- the `e3` obligation that depends on it;
- the implementation blast radius;
- applicable governing references;
- whether the issue is required for correctness or merely desirable cleanup;
- the smallest viable response options;
- the cost/risk of pulling it into the current arc;
- the consequence of deferring it.

The executor MUST NOT decide the architectural disposition itself.

---

## 2.3 Human Disposition

The human authority may choose one of four dispositions:

### A. Use current posture

The existing architecture is sufficient for `e3`.

No architecture work is pulled into the arc.

### B. Narrow local remediation

A minimal architecture correction is authorized because it is directly required for `e3` correctness and remains bounded.

### C. Prerequisite slice

The issue is required for `e3`, but is too broad to absorb safely.

A bounded prerequisite slice is opened and must complete before `e3` resumes.

### D. Defer / successor arc

The issue is real but not load-bearing for the current remediation.

It is preserved as a follow-up finding and remains outside the current implementation scope.

---

## 2.4 Scope Rule

The governing rule is:

> **Emergent architectural dependencies are in scope for discovery and human adjudication; they are not automatically in scope for implementation.**

This prevents two opposite failures:

```text
ignore a real architectural prerequisite
```

and:

```text
allow e3 remediation to expand into a system-wide architecture rewrite
```

**Known baseline findings are not gates by themselves (amendment 2026-09-14).** A disclosed baseline anomaly or pre-experiment harness finding does not trigger an Emergent Architecture Gate merely by being encountered. A gate is required only if execution establishes that the known condition creates a materially unresolved dependency beyond its frozen disposition or granted execution authority. Architecture becomes a gate when it becomes load-bearing, not merely when it exists.

---

## 2.5 Canon Inputs

Where applicable, the lane should evaluate current repository reality against established system references, including:

- TIA canon exemplar;
- Transactional Outbox Wave 2;
- Exemplar Slice Discipline;
- governing ADRs;
- current SGSL output;
- current implementation reality.

Historical implementation-status claims in older references MUST be re-verified against the current repository.

The canon constrains intended behavior.

The repository determines present reality.

---

# 3. Harness Efficacy — First Real Field Test

## 3.1 Purpose

The `e3` remediation is the first time the completed Lane 1 + Lane 2 harness is being used to coordinate a real remediation rather than prove itself as an exemplar.

The experiment MUST therefore observe the harness itself.

The goal is not to redesign the harness during execution.

The goal is to determine how well the realized harness performs when exposed to real implementation pressure.

Harness findings observed before bifurcation are preserved as pre-experiment field evidence and are not attributed comparatively to either swim lane (amendment 2026-09-14; first instance: HF-001 in `../90-status/HARNESS-FIELD-FINDINGS.md`).

---

## 3.2 Required Observations

Each swim lane MUST record where the harness:

- materially reduces ambiguity;
- correctly preserves governance boundaries;
- exposes contradictions usefully;
- provides useful blast-radius or eligibility structure;
- makes human authority clearer;
- preserves continuity across execution;
- catches stale assumptions;
- supports post-build proof;
- prevents premature closure.

It MUST also record where the harness:

- blocks progress unnecessarily;
- lacks required information;
- lacks a necessary capability;
- requires manual workaround;
- creates excessive ceremony;
- produces ambiguous state;
- exposes an incorrect assumption;
- fails to model an observed real-world transition;
- requires additions before broader reuse.

---

## 3.3 Failure Is Evidence

Harness failures are not to be hidden or immediately generalized away.

Any meaningful harness failure or limitation MUST be preserved with:

- observed symptom;
- triggering condition;
- expected behavior;
- actual behavior;
- effect on remediation;
- whether execution could continue safely;
- workaround, if any;
- whether the issue appears exemplar-local or structurally reusable.

A failure may be a more valuable result than a green path.

---

## 3.4 No Automatic Harness Expansion

A swim lane MUST NOT add generalized harness machinery merely because a limitation is discovered.

A discovered limitation may result in:

```text
record only
```

or:

```text
human-ratified narrow correction
```

or:

```text
successor harness arc
```

The default is observation and preservation.

Generalization requires separate authority.

---

# 4. Shared Experimental Record

The final comparative record MUST therefore distinguish three evidence classes:

## A. Execution-model evidence

Examples:

- detailed EXEC churn;
- thin-contract autonomy;
- human intervention burden;
- execution-plan correction;
- oracle performance;
- recovery behavior.

## B. Harness efficacy evidence

Examples:

- Lane 1 usefulness;
- Lane 2 usefulness;
- coordination friction;
- missing capabilities;
- stale-state handling;
- post-build proof quality;
- human-gate usability.

## C. Emergent architecture evidence

Examples:

- outbox posture;
- TIA/exemplar mismatch;
- graph mutability requirement;
- infrastructure prerequisite;
- architecture decision that execution cannot lawfully make.

These classes MUST NOT be collapsed into one generic “finding” bucket.

---

# 5. Definition-of-Done Additions

In addition to the existing FIB DoD, the terminal review MUST answer:

### Emergent Architecture

- Did either lane encounter an architectural dependency that required human adjudication?
- Was it classified as use-current, narrow-remediation, prerequisite-slice, or defer?
- Was any architecture work pulled into scope without explicit ratification?

### Harness Field Test

- Did Lane 1 provide useful semantic guidance during real remediation?
- Did Lane 2 materially improve coordination, authority preservation, continuity, or proof?
- Where did the harness create friction?
- What harness failures or missing capabilities were observed?
- Which observations require future correction versus no action?
- Did either lane silently generalize the harness to compensate for a local problem?

### Preservation

- Are all material failures, interventions, limitations, and architectural findings preserved in the experimental record?
- Can a future Lane 3 or harness review distinguish execution-model failure from harness failure from architectural prerequisite?

---

# 6. Containment

This addendum does NOT authorize:

- a transactional-outbox rewrite by default;
- a TIA redesign;
- general graph mutation;
- Lane 3 implementation;
- a new generic harness framework;
- broad remediation of every architecture defect encountered;
- automatic expansion of `e3` scope.

Its purpose is to make those issues **visible, classifiable, and human-ratified** when they emerge.

---

# 7. Compact Operating Rule

```text
During e3 remediation:

If execution finds a deeper architecture dependency:
    STOP
    RECORD
    PRESENT OPTIONS
    HUMAN RATIFIES SCOPE

If the harness helps or fails:
    OBSERVE
    CLASSIFY
    PRESERVE
    DO NOT GENERALIZE AUTOMATICALLY
```

The experiment remains centered on the same primary question:

> **Can a thinner execution model replace detailed EXEC machinery without weakening governed outcomes?**

The `e3` remediation additionally becomes the first empirical field record of whether the completed harness itself is useful under real remediation pressure.
