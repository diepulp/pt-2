# Gate L2-H1 — Ratification Record

**Discharges:** PRD-096 §8 DoD (Gate L2-H1) · **ADR-067-A §1.3 / §1.5** · FIB **§L Q3** (field level)
**Ratified:** 2026-09-03 by the human scope authority
**Sequencing:** before EXEC implementation, mirroring the **Gate H9** precedent
**Disposition:** **PASS** — HG-1…HG-4 ratified **individually**

## 1. What was asked, and why the shape of the ask matters

ADR-067-A §1.5 ratified the *taxonomy* and the rule that each human-only claim is ratified
individually once a PRD names fields. PRD-096's **fourth audit** established why the ask is the
four **leaves** and not the `human_gate_decisions[]` aggregate:

> One gate record carries **six leaves under two different authorities**. Classifying the aggregate
> "human-only" while a capability writes two of its members asserts a class the members do not
> share — and **Gate L2-H1 ratifies this exact boundary**, so it cannot ratify "human-only" for a
> record a capability partly writes.

```
   human supplies HG-1…HG-4          runtime supplies timestamp + checkpoint id
              │                                        │
              └──────────────┬───────────────────────┘
                             ▼
              gate-recording capability  ← ATOMIC ASSEMBLER, not author
                             ▼
        append one immutable HumanGateDecision record
```

**Authority follows information provenance, not who executes the write.**

## 2. The four ratified claims

| # | Field | Class | Ruling |
|---|---|---|---|
| **HG-1** | `decision` | human-only | **PASS** — *"`grant` \| `deny` is itself the authority act. No deterministic/capability producer can lawfully originate it."* |
| **HG-2** | `granted_by` | human-only | **PASS, with limitation** — see §3 |
| **HG-3** | `rationale` | human-only | **PASS** — *"authored human judgment and cannot lawfully be reconstructed by the coordinator."* |
| **HG-4** | `selected_route` | human-only | **PASS** — *"For `e3`, two routes remain permitted and human judgment is required. This is the sole lawful origin of the route used by `HumanGateGranted`."* |

**Outside the ask, confirmed correctly excluded:**

| # | Leaf | Class |
|---|---|---|
| **GC-1** | `granted_at` | capability-produced — a machine timestamp is an external input, not a pure function over other fields |
| **GC-2** | `bound_checkpoint_id` | capability-produced — the runtime's own id, determined by no case-state field |

## 3. HG-2's recorded limitation and reclassification trigger

Ratified verbatim:

> *"In this exemplar it is human-supplied identity. It provides **attribution, not authenticated
> non-repudiation**. If a later implementation automatically derives identity from an authenticated
> principal, its information provenance changes and the classification must be reconsidered."*

**This is a binding implementation constraint, recorded as `DEC-097-10`.** WS6 takes `granted_by`
as an **explicit operator-supplied argument** and must not default to `os.getlogin()`, `$USER`,
`getpass.getuser()`, a git identity, or any ambient principal — with a test asserting the value is
absent when not supplied.

The trap is that such a default reads as pure convenience. It is not: it moves the value's
provenance from human to capability, and the taxonomy runs on provenance. **It would silently
invalidate this ratification** — the gate would have ratified "human-only" for a value a capability
now originates. Changing it is a **re-ratification act**.

Consistent with PRD-096 §C.7's deferred-risk posture: a `--granted-by` flag under a single
maintainer manufactures the appearance of authenticated identity the same way independent
change-control would manufacture the appearance of independent review. What the exemplar **does**
prove is that the decision is bound to `case_id` **and** to the checkpoint id it was granted
against (SEC **C2**), and that it **stops authorizing** when its basis moves (§C.3) — defeating the
*replay* half of threat **T2**, not the *forgery* half.

## 4. Disposition

> **GATE_L2_H1 — PASS.** HG-1, HG-2, HG-3 and HG-4 individually ratified as human-only against
> ADR-067-A §1.3's frozen taxonomy. GC-1 and GC-2 confirmed outside the ask.

All **22** authority assignments (16 whole fields + 6 gate-record leaves) now carry exactly one
frozen class, with the four human-only claims ratified individually as ADR-067-A §1.5 requires.
