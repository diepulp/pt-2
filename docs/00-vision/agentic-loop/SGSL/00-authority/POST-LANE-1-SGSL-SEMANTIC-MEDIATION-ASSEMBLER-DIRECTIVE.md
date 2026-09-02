# Post–Lane 1 SGSL Semantic Mediation Assembler Directive

**Status:** Immediate post–Lane 1 follow-up / Lane 2 prerequisite  
**Scope:** Thin integration boundary over the completed SGSL Lane 1 v0 capabilities  
**Trigger:** Lane 1 WS_EFFICACY closure  
**Precondition:** Lane 1 v0 is complete, including resolution of any efficacy-blocking live-path provenance gaps  
**Consumes:** Ratified `SEMANTIC-MEDIATION-SCHEMA-v0`, SGSL callable primitives, ADR-066 responsibility/judgment boundary  
**Does not authorize:** new governance reasoning, graph mutation, transport exposure, MCP, Lane 2 coordination machinery, or generalized execution infrastructure

---

## 1. Purpose

Lane 1 establishes the Software Governance Semantic Layer (SGSL) as a bounded, machine-readable interface over the existing deterministic Org-Graph / Steward governance mechanics.

Its v0 implementation exposes constituent capabilities such as:

```text
query_governance(...)
evaluate_seam(...)
get_evidence(...)
```

and ratifies the unified `semantic_mediation` contract shape.

The immediate follow-up is to make that ratified contract **live as one coherent consumer-facing SGSL result**.

This directive therefore authorizes a thin **Semantic Mediation Assembler**.

The assembler exists to answer:

> **Can a consumer provide the exemplar seam and receive one complete, schema-conformant `SemanticMediationResult` without independently knowing how SGSL's internal primitives must be called, joined, normalized, or ordered?**

---

## 2. Why This Is a Separate Follow-Up

The assembler is intentionally sequenced **after Lane 1 terminates**.

Lane 1 proves:

- the deterministic semantic substrate;
- semantic parity with the existing Steward ruling for the exemplar;
- caller-visible governance primitives;
- evidence and provenance behavior;
- uncertainty typing;
- the ADR-066 judgment boundary;
- the authoritative v0 machine contract.

The assembler proves a different concern:

> **consumer-facing composition of those already-proven capabilities.**

Keeping these separate prevents a late integration concern from silently changing Lane 1's semantic responsibilities during its efficacy review.

The sequence is:

```text
LANE 1 v0
semantic substrate + primitives + ratified contract
        ↓
WS_EFFICACY
Lane 1 hypothesis closed
        ↓
POST-L1 ASSEMBLER
mechanical composition boundary
        ↓
one end-to-end e3 SemanticMediationResult
        ↓
LANE 2
coordination plane consumes assembled SGSL contract
```

---

## 3. Core Decision

> **The assembler SHALL compose existing SGSL capabilities into the ratified `SemanticMediationResult` contract. It SHALL NOT introduce new governance semantics, judgment, route selection, authority assignment, or constitutional mutation.**

Its allowed verbs are inherited from ADR-066:

```text
expose
compose
normalize
type
bound
```

Its forbidden verbs include:

```text
choose
ratify
reinterpret
invent
promote
mutate governance
```

The assembler is integration plumbing, not a new reasoning tier.

---

## 4. Target Shape

Conceptually:

```text
Consumer / Lane 2
        │
        ▼
semantic_mediation(...)
        │
        ▼
┌──────────────────────────────┐
│ SGSL ASSEMBLER               │
│                              │
│ query_governance(...)        │
│ evaluate_seam(...)           │
│ get_evidence(...)            │
│ provenance composition       │
│ uncertainty normalization    │
│ contract validation          │
└──────────────┬───────────────┘
               ▼
      SemanticMediationResult
               │
               ▼
SEMANTIC-MEDIATION-SCHEMA-v0
```

The exact public function/class name is an implementation decision. `semantic_mediation(...)` is illustrative.

---

## 5. Required Behavior

The assembler should:

1. accept a bounded SGSL request for a supported subject/seam;
2. invoke the appropriate existing SGSL primitives;
3. preserve each primitive's existing semantics;
4. compose the outputs into `SemanticMediationResult`;
5. preserve evidence bindings and derivation provenance;
6. preserve governed uncertainty without collapsing finding-level state incorrectly;
7. preserve historical/source-only fields only where the ratified contract permits them;
8. enforce the ADR-066 judgment boundary;
9. validate the completed result against the ratified v0 schema;
10. return the completed typed result to the caller.

For the Loyalty `e3` exemplar, one call should be sufficient for a consumer to recover the governed machine-readable understanding previously available primarily through the Steward ruling.

---

## 6. Judgment Firewall

The assembler must not become a hidden replacement for the former Steward judgment tier.

In particular:

```text
evaluate_seam
      ↓
permitted routes / obligations / uncertainty
      ↓
ASSEMBLER
      ↓
same permitted routes / obligations / uncertainty
```

It must never become:

```text
permitted alternatives
      ↓
ASSEMBLER DECIDES
      ↓
selected governance answer
```

`selected_route_reason`, admissibility decisions, authoritative-site assignments, or equivalent judgment-tier fields may only be preserved when already lawfully present as historical/source information under the ratified contract.

The assembler may echo.

It may not author.

---

## 7. Provenance Requirement

The assembler must consume the **live caller-visible provenance** established by Lane 1.

A completed result must not rely on unreachable helper types or scratchpad-only assembly to satisfy provenance obligations.

For the real `e3` path, the assembled result should preserve, where required by the ratified contract:

```text
capability invoked
deterministic rule identifier
graph / ruleset version
evidence bindings
derivation reference
```

The assembler must not fabricate missing provenance.

If required provenance is absent from a constituent live result, assembly must fail closed or return the ratified uncertainty/failure posture rather than inventing the missing fact.

---

## 8. Contract Authority

The assembler is subordinate to the H9-ratified:

```text
SEMANTIC-MEDIATION-SCHEMA-v0
```

The schema is the current authoritative v0 output contract.

Therefore:

- the assembler does not redesign the schema;
- the assembler does not silently add fields;
- the assembler does not reinterpret field meaning;
- examples remain illustrative;
- runtime output must validate against the ratified schema.

If implementation reveals that the ratified schema cannot represent a lawful live result, work must stop and return to governance rather than silently changing either side.

---

## 9. Lane 2 Prerequisite

The assembler is a **hard prerequisite for Lane 2 implementation**.

Lane 2 SHALL consume the assembled SGSL contract rather than independently orchestrating SGSL primitives.

This boundary is intentional:

```text
Lane 2
   │
   ▼
assembled SemanticMediationResult
   │
   ▼
coordination / eligibility / case state
```

Not:

```text
Lane 2
   ├── query_governance()
   ├── evaluate_seam()
   ├── get_evidence()
   ├── decide how to combine them
   └── reconstruct semantic state
```

The latter would leak semantic-composition responsibility into the coordination plane and allow Lane 2 to become an accidental second SGSL.

Lane 2 may request narrower SGSL evidence/query operations where the ratified interface explicitly supports them, but its normal semantic intake for a case should be the assembled contract.

---

## 10. Exemplar Proof

The first and only required proof for this follow-up is the already-authorized Loyalty `e3` seam.

Success requires:

```text
e3 request
   ↓
live assembler
   ↓
SemanticMediationResult
   ↓
schema validation = GREEN
   ↓
semantic parity with Lane 1 oracle = GREEN
```

The proof should establish that:

- no scratchpad/manual joining is required;
- the result is produced through committed runtime code;
- all required fields are populated or lawfully nullable;
- evidence remains individually bound;
- derivation provenance is live and traceable;
- uncertainty semantics remain intact;
- `evaluate_seam` has not acquired selection authority;
- the assembled result contains no invented governance conclusion;
- output validates against the exact H9-ratified schema.

---

## 11. Consumer Efficacy Check

Beyond structural validation, perform one consumer-oriented check:

> **Can a downstream agent receive the assembled `e3` result and recover the same governed understanding as the Steward exemplar without being given the Steward prose artifact or knowledge of SGSL's internal call sequence?**

This is not a new reasoning benchmark.

It is confirmation that SGSL now functions as a coherent semantic boundary rather than a collection of primitives.

---

## 12. Containment

This follow-up must remain small.

### In scope

- committed assembler/composer;
- existing SGSL primitive invocation;
- typed result construction;
- provenance/evidence composition;
- schema validation;
- `e3` end-to-end test;
- consumer-facing callable boundary;
- documentation of the callable contract.

### Out of scope

- constitutional graph mutation;
- automatic governance promotion;
- new ontology nodes/edges;
- new governance decision semantics;
- new deterministic route selection;
- MCP;
- REST/RPC transport;
- A2A;
- distributed deployment;
- persistence/checkpointing;
- Lane 2 case state;
- capability routing;
- human interrupt/resume;
- generalized orchestration;
- Lane 3 execution machinery.

---

## 13. Failure Conditions

The follow-up should stop rather than broaden scope if:

1. assembly requires changing existing governance meaning;
2. the ratified schema cannot represent a lawful live result;
3. a required field can only be populated through new judgment;
4. evidence/provenance must be fabricated to satisfy the schema;
5. the assembler requires direct raw graph traversal that bypasses the SGSL boundary;
6. Lane 2-specific coordination logic is required to construct the semantic result;
7. implementation requires transport or distributed-runtime decisions.

Any of these is an architectural finding, not permission to enlarge the assembler.

---

## 14. Success Criteria

The assembler follow-up is complete when:

- a committed live callable constructs `SemanticMediationResult`;
- the callable composes existing SGSL capabilities rather than duplicating their logic;
- the real Loyalty `e3` path produces a complete lawful result;
- the result validates against the exact H9-ratified v0 schema;
- live derivation provenance is present as required;
- semantic parity with the Lane 1 exemplar/oracle is preserved;
- no judgment-tier selection is introduced;
- no existing constitutional/Org-Graph mechanics are duplicated or mutated;
- a downstream consumer does not need to know the internal SGSL primitive call sequence;
- Lane 2 can treat SGSL as one stable semantic dependency.

---

## 15. Completion Claim

The assembler follow-up should make only this claim:

> **The Lane 1 SGSL semantic capabilities have been composed behind a live, schema-conformant consumer boundary. For the Loyalty `e3` exemplar, a caller can obtain the ratified `SemanticMediationResult` directly, with evidence and derivation provenance preserved, without reconstructing SGSL internals or crossing the ADR-066 judgment boundary. Lane 2 may now consume SGSL as a stable semantic prerequisite.**

It should not claim:

- SGSL is a generalized governance platform;
- the constitutional graph is mutable;
- governance can self-correct;
- Lane 2 is implemented;
- SGSL is exposed over MCP or another transport;
- the former Steward judgment function has been automated.

---

## 16. Deferred Constitutional Evolution

A separate concern has now emerged and should remain explicitly deferred:

> **How does validated remediation learning lawfully alter or supersede the current authoritative governance represented by the constitutional graph?**

The assembler does not answer this question.

The current posture remains:

```text
SGSL may expose model insufficiency
        ↓
remediation may produce new evidence
        ↓
candidate governance change may emerge
        ↓
authorized governance act required
        ↓
only then may active constitutional state evolve
```

The constitutional graph should therefore remain **non-self-mutating**, not assumed permanently immutable.

A future direction should define versioned constitutional evolution, supersession, and authorized graph mutation separately.

---

## 17. Governing Sequence

```text
LANE 1
prove meaning
   ↓
WS_EFFICACY
close Lane 1
   ↓
ASSEMBLER
prove consumability
   ↓
one-call e3 semantic result
   ↓
LANE 2
coordinate capabilities against SGSL
   ↓
future Lane 3
generalized execution only if justified
```

> **Lane 1 proves the semantic substrate.  
> The assembler makes that substrate consumable as one contract.  
> Lane 2 coordinates against that contract.**

---

## Addendum (2026-08-31) — Semantic Parity Scope Clarification

**Decided by:** Human (Vladimir Ivanov), during EXEC-096 pre-dispatch review.

**Trigger:** EXEC-096's implementation planning surfaced an architectural fact this directive did not yet state precisely: of the fields on the ratified `SemanticMediationResult` envelope, four (`governance_axis`, `admissibility_decision`, `required_sdlc_artifact`, `selected_route_reason`) are HISTORICAL/SOURCE-ONLY and are never computed by any live SGSL primitive (`query_governance`, `evaluate_seam`, `get_evidence`) — confirmed by direct field-by-field diff of the two checked-in `e3` example instances, where these four fields are the ONLY fields that differ between them; every other field is byte-identical. §10's exemplar proof and §14's success criteria both use the phrase "semantic parity with Lane 1 oracle/exemplar," without stating whether that parity obligation extends to these four judgment-tier fields. Read literally, it could be misunderstood to require reproducing them — which would force EXEC-096 to choose between an assembler-internal read of an old Steward ruling file (making the new contract secretly depend on the artifact it exists to supersede) or an unvetted caller-supplied judgment-injection channel (letting any caller stamp unverified judgment into a result Lane 2 is directed, per §9, to trust as-is). Both were considered during EXEC-096 review and rejected. Rather than let the EXEC-SPEC silently narrow this directive's own stated success criterion to resolve the tension, the directive itself is clarified here, per §13's own principle that a genuine gap between what is required and what can lawfully be produced is an architectural finding to be settled at the governance layer, not inside the artifact meant to implement it.

**Clarification (supersedes the literal reading of §10/§14 on this point only; no other text in §1–§17 is altered):**

> **Semantic parity, for the purposes of §10 and §14, means parity over every fact lawfully derivable from the live SGSL interface (`query_governance`, `evaluate_seam`, `get_evidence`).** Historical/judgment-tier fields that SGSL's live primitives are not authorized to produce — currently `governance_axis`, `admissibility_decision`, `required_sdlc_artifact`, and `selected_route_reason` on the `SemanticMediationResult` envelope — are excluded from the live parity obligation and remain lawfully `null` under the ratified schema's own `anyOf [..., null]` typing. Their population is out of scope for the assembler and would require a separately authorized, provenance-bearing judgment interface — a future direction, not a retroactive reinterpretation of this one.

§10's proof diagram is accordingly read as:

```text
e3 request
   ↓
live assembler
   ↓
SemanticMediationResult
   ↓
schema validation = GREEN
   ↓
live-derivable semantic parity = GREEN
   ↓
judgment-only fields = lawfully null
```

This clarification changes no other requirement in this directive: containment (§12), failure conditions (§13), and the completion claim (§15) are unchanged and still govern. It resolves an ambiguity in what "parity" already meant given the live primitives' own proven boundaries (Lane 1's own adversarially-reviewed judgment firewall) — it does not relax, expand, or reinterpret governance meaning itself.
