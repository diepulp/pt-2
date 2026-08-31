# SGSL Capability Gap Map

**Purpose:** for every capability the FIB
(`docs/00-vision/agentic-loop/SGSL/00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md`)
requires of SGSL v0, map it to the existing implementation evidence in
`ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md` and assign exactly one disposition:
**RETAIN / ADAPT / EXTRACT / COMPOSE / NEW / DEFER.**

Read the baseline first — this document does not re-derive evidence, it cites
it. Disposition definitions are the investigation doc's own:

| Disposition | Meaning |
|---|---|
| RETAIN | Existing API already provides the capability adequately |
| ADAPT | Capability exists but its contract/exposure needs semantic hardening |
| EXTRACT | Capability exists but is trapped inside CLI/Steward/report composition |
| COMPOSE | Desired capability already exists through composition of multiple current primitives |
| NEW | No implementation currently provides the required semantics |
| DEFER | Proposed capability is unnecessary for the e3 proof |

---

## 1. The three required capability families (FIB §5.1, §6.1, §7)

### 1.1 `query_governance(subject, scope=None)`

```
requirement: FIB §5.1/§6.1 — "what is known under current governance?" for an
  arbitrary subject
existing implementation evidence:
  - steward_report.build_ruling (baseline §4.1, lines 550-727) assembles a full
    governance-state envelope, but ONLY for the one entry in CURATED_REQUESTS
    (baseline §4.2, lines 120-127)
  - queries.py's 12 traversals (baseline §3.1) already answer arbitrary-subject
    graph questions (get_organ, get_relationship, get_known_fractures, etc.) —
    just not packaged as one call, and with no governance-tier fields at all
    (baseline §3.3)
disposition: EXTRACT, with a COMPOSE component
justification: >
  The SHAPE of "everything known about a subject" already exists and is
  fully realized — for one subject. The generalization work is not new graph
  mechanics; it is (a) extracting build_ruling's envelope-assembly logic away
  from its single hardcoded CURATED_REQUESTS lookup, and (b) composing the
  already-existing queries.py primitives to answer the anatomy-layer half of
  the envelope for a NEW subject. The governance-tier half (governing_
  decisions, control_coverage, authority_site_facts) has NO general
  mechanism at all beyond the one e3 binding — every governance fact for
  a new subject would require a NEW governance_binding block authored by a
  human on that edge (an out-of-scope act per FIB §7: "no second seam, edge,
  or meaning"). So for the e3 proof specifically, "generalizing subject
  resolution" is moot — cardinality 1 is exactly what the FIB's own scope
  narrowing (§9.1 scope note) requires. EXTRACT captures this precisely:
  the capability exists, is correct, and is trapped in a hardcoded table
  the FIB does not ask to widen.
```

### 1.2 `evaluate_seam(seam_id, evidence_refs=None)`

This requirement splits into two genuinely different capabilities that the
current system treats very differently. **This split is the single most
important finding in this investigation.**

```
requirement: FIB §5.1/§6.1 — "what follows under current rules?"
existing implementation evidence (CHECKING direction):
  - validate_governance.validate_graph_governance / validate_ruling_governance
    (baseline §5, lines 401-628) — a fully deterministic rule engine that
    checks an ALREADY-AUTHORED binding or ruling against C2/C5/C6/C9/AC-3/AC-4
  - derive_permitted_sdlc_routes / derive_human_decision_triggers (baseline
    §4.3, lines 450-547) — fully deterministic, produce the SET of permitted
    routes and the escalation triggers from graph facts, no LLM involved
disposition (checking direction): RETAIN
justification: >
  "Given a proposed judgment (or the mechanical facts), does it conform to
  the rules?" is already answered by code, deterministically, with zero LLM
  involvement, and is exercised by 8/8 tests in test_governance_binding.py
  including negative fixtures. This is genuinely SGSL-shaped symbolic
  evaluation and already exists.

existing implementation evidence (GENERATING direction):
  - NONE in code. The generative step — selecting ONE member from
    permitted_sdlc_routes, writing selected_route_reason, setting
    admissibility.decision/admitted_scope/explicit_exclusions/containment,
    setting the final next_artifact — happens exclusively in
    .claude/skills/constitutional-graph-steward/SKILL.md (baseline §6),
    an LLM-followed natural-language procedure, not deterministic code.
disposition (generating direction): NEW — with a load-bearing structural
  tension flagged below, not resolved here
justification: >
  No implementation anywhere produces a NEW seam judgment deterministically
  from evidence_refs. The FIB requires Lane 1 to be "mostly-symbolic,
  deterministic" (§3) and explicitly forbids "an LLM embedded inside the
  SGSL boundary" (§8, out of scope). But the ONLY existing implementation of
  exactly this generative step is an LLM (the Steward skill). Mechanizing
  route SELECTION (not just the route SET) would mean encoding the skill's
  §3a reasoning rules — "cite an authority that actually supports the
  proposition," "state why the alternatives lost," judgment calls the base
  arc's own FIB §10 explicitly protects as NON-preordainable ("no PRD, EXEC,
  or pipeline may preordain it"). Building a deterministic evaluate_seam
  that performs this selection would either (a) collide with FIB §10's own
  invariant by preordaining what has always been reserved as judgment, or
  (b) require a narrower evaluate_seam scoped to what is ALREADY mechanical
  — the permitted-route SET and the escalation triggers, both of which
  already exist as RETAIN — and leave route SELECTION as a downstream
  consumer's job, never SGSL's. This is a scope question about what
  evaluate_seam is actually FOR, not an implementation gap this
  investigation can close. It should be surfaced to the PRD/EXEC author
  explicitly, per this skill's own routing boundary (constitutional-
  identity-adjacent scope questions route to a human, not resolved here).
```

### 1.3 `get_evidence(claim_id=None, seam_id=None)`

```
requirement: FIB §5.1/§6.1 — "what inspectable support exists?"
existing implementation evidence:
  - QueryResult.traversal_evidence (baseline §3, lines 33-40) — every one of
    the 12 queries returns evidence as a byproduct of the call
  - per-block evidence_path/evidence_anchor already present on
    governing_decisions[].implementation_posture[] (steward_report.py
    311-322), control_coverage[].bound_evidence (365-368, 370-373),
    authority_site_facts.observed_competing_sites[] (414-423) — i.e.
    structured, path+anchor-addressed evidence already exists per-finding
  - validate_governance._anchor_resolves (226-243) already verifies a cited
    line-range anchor actually exists in the file, not just that the path
    resolves — evidence is already validated, not merely cited
disposition: NEW (the standalone retrieval-by-id capability), RETAIN/COMPOSE
  (the underlying evidence data model)
justification: >
  There is no callable anywhere in the stack that takes a bare claim_id or
  seam_id and returns evidence WITHOUT first running the full query or
  ruling that produced it. Evidence is always a side effect of asking a
  different question, never independently addressable. But the underlying
  discipline — structured, path+anchor evidence, per-finding, already
  existence-checked — is already mature and consistent across the codebase
  (queries.py's traversal_evidence, steward_report.py's per-block evidence
  fields, validate_governance.py's anchor resolution). A get_evidence
  wrapper is new PLUMBING (an index by id over data that already exists in
  the right shape), not a new evidence MODEL. This matches the FIB's own
  §5.3 posture: reuse-vs-build for "structured validate/evaluate results"
  and "raw-driver/result normalization" is exactly this kind of plumbing.
```

### 1.4 Optional: `trace_authority(subject)`

```
requirement: FIB §6.1 — optional, "only if trivial to add without new machinery"
existing implementation evidence:
  - queries.get_regulatory_status (baseline §3.1, lines 196-211) — flat
    authority_owner scalar
  - steward_report.build_authority_site_facts (baseline §4.3, lines 402-447)
    — the full ADR-065-firewalled authority state, already a direct read off
    the frozen edge
disposition: COMPOSE
justification: >
  Both halves of "trace the authority state of a subject" already exist as
  separate reads. Wiring them together into one callable for the e3 subject
  requires no new graph mechanics, no new query, no new field — literally
  what the investigation doc's COMPOSE category exists to name. Trivial to
  add, per the FIB's own optional-capability bar.
```

### 1.5 Optional: `check_conformance(subject, implementation_ref)`

```
requirement: FIB §6.1 — optional, "only if trivial to add without new machinery"
existing implementation evidence:
  - governing_decisions[].implementation_posture[] (steward_report.py
    284-342) records posture (implemented/partially_implemented/bypassed/
    absent) PER decision, with its own evidence
disposition: NEW
justification: >
  What exists is a LOOKUP of posture facts a human pre-authored into the
  governance_binding at graph-amendment time — it is not a function that
  evaluates an arbitrary implementation_ref against an invariant at request
  time. A literal check_conformance(subject, implementation_ref) implies
  analyzing code the graph does not already carry a pre-authored verdict
  for, which is new semantic machinery, not composition of what exists.
  Not trivial; does not meet the optional-capability bar as written.
```

---

## 2. Required result shape (FIB §6.2–§6.10)

### 2.1 Result separation (§6.2)

```
requirement: subject/focus, governance state, authority state, findings,
  evidence, derivation provenance, boundary/limitations, human-decision
  requirement, advisory next capability — kept structurally distinct
existing implementation evidence:
  - STEWARD-RULING-SCHEMA-v0.yaml (31 required fields, v0.1.0) already
    separates: request/affected_* (subject), obligation_status/governing_
    decisions/control_coverage (governance state), authority_status/
    authority_site_facts (authority state), known_fractures/implicated_
    invariants/observed_sibling_hazards/control_gaps (findings),
    traversal_evidence + per-block evidence_path/anchor (evidence),
    human_decision_required/reason/trigger (human-decision requirement),
    next_artifact/permitted_sdlc_routes/required_sdlc_artifact (advisory
    next capability)
disposition: RETAIN, with ADAPT for two sub-elements (derivation
  provenance, boundary/limitations — see §2.4/§2.5 below)
justification: >
  Seven of the nine required categories are ALREADY typed, separate top-
  level (or clearly-scoped nested) fields in a schema-enforced contract,
  not prose. This is a stronger realization of FIB §6.2 than the FIB's own
  §6.9 illustrative shape sketches — the ruling schema splits governance
  state and authority state into genuinely separate blocks
  (control_coverage vs authority_site_facts) rather than one merged
  "result" object.
```

### 2.2 Per-finding subject binding, `focus_ref` (§6.3)

```
requirement: every finding/evidence item carries its own subject/source binding
existing implementation evidence:
  - observed_competing_sites[] items carry their own evidence_path/anchor
    (steward_report.py 414-423)
  - implementation_posture[] items carry their own evidence_path/anchor
    (311-322)
  - control_coverage[] entries carry invariant_id + gap_source + per-item
    bound_evidence (345-378)
disposition: ADAPT
justification: >
  The BINDING already exists per-item; what does not exist is a UNIFORM key
  name (focus_ref or equivalent) spanning every finding/evidence type. Each
  block currently names its own binding field differently
  (evidence_path/anchor vs gap_source vs provenance). Hardening this into
  one consistent nomenclature across a new semantic_mediation contract is
  exactly "semantic hardening of an existing contract" — the ADAPT
  definition verbatim. No new evidence-binding MECHANISM is required.
```

### 2.3 Evidence support vs derivation provenance (§6.4)

```
requirement: evidence_refs (which facts support the conclusion) kept
  distinct from derivation (which deterministic rule/operation produced it)
existing implementation evidence:
  - evidence support: RETAIN, per §2.2 above
  - derivation: the DEC-BUILD-1 inline-YAML-comment workaround
    (_annotate_direct_read_provenance, steward_report.py 219-241) is the
    ONLY place derivation-style provenance is emitted at all, and it is
    emitted as a COMMENT specifically because the frozen ruling schema
    forbids additive fields (docstring, lines 219-229) — i.e. the codebase
    has ALREADY hit exactly the tension FIB §6.4 anticipates and worked
    around it the same way FIB §6.4 pre-authorizes ("if deferred, the PRD
    must explain how reproducibility remains adequate")
disposition: EXTRACT
justification: >
  The information a derivation field would carry already exists — implicitly,
  in code structure and docstrings (e.g. "DEC-094-4: direct read off the
  frozen e3 block, queries.py untouched" is a literal, quotable derivation
  fact for every governance-tier field). It has never been EMITTED as
  machine-readable data because the wrapped contract (steward_ruling) is
  frozen. Since SGSL's own contract (semantic_mediation) is explicitly a
  NEW, separate contract that wraps steward_ruling without amending it
  (FIB §14), this is not a NEW capability to build — it is extracting
  already-known-but-unemitted provenance at the wrapping layer, where the
  frozen-schema constraint that blocked it no longer applies.
```

### 2.4 Rejected evidence remains auditable (§6.5)

```
requirement: a rejected/non-admissible/superseded finding retains its
  evidence trace, is not erased
existing implementation evidence:
  - control_coverage[].bound_evidence MAY be empty and is emitted as-is —
    "an empty array is a FINDING... not an omission" (steward_report.py
    360-361), enforced by validate_governance's SEC-T2 check (488-496:
    zero control_gaps would be the FIRST "controlled" claim and is rejected)
  - validate_governance.GovernanceReport's three-channel design (108-141) —
    review_obligations are recorded and routed to standing human review,
    "NEVER counted as satisfied" (37-41), never silently dropped
disposition: RETAIN
justification: >
  This is not merely present but actively enforced by a dedicated check
  (SEC-T2) whose entire purpose is preventing exactly the failure mode
  §6.5 warns against (a finding quietly becoming invisible). Nothing to
  build.
```

### 2.5 Required authority fields (§6.6)

```
requirement: observation_status, authority_status, authoritative_site,
  human_decision_required, human_decision_reason — typed, no prose parsing
existing implementation evidence:
  - authority_site_facts (STEWARD-RULING-SCHEMA-v0.yaml, lines 384-438) —
    all five present, byte-for-byte, as enum/nullable-string typed fields
  - build_authority_site_facts (steward_report.py 402-447) — the ADR-065
    independence of observation_status/authority_status enforced in code
disposition: RETAIN
justification: >
  Exact match. This is the single most mature part of the entire stack —
  it is the concrete implementation of the ADR-065 firewall this skill
  already treats as a non-negotiable invariant, and it predates the SGSL
  hypothesis by a full arc (EXEC-094).
```

### 2.6 Runtime uncertainty taxonomy (§6.7)

```
requirement: typed equivalents of conformant / non_conformant / contested /
  insufficient_evidence / unsupported_scope / invalid_request / internal_failure
existing implementation evidence:
  - authority_status enum: [ratified, contested, provisional] — "contested"
    exists (ruling schema, line 403)
  - admissibility.decision enum: [admit, admit_with_containment,
    requires_decision, defer] — different vocabulary, adjacent semantic space
  - an unmapped/uncurated request currently raises StewardReportError and
    exits non-zero with a stderr message (steward_report.py 130-131,
    553-558) — NOT a structured unsupported_scope response object
  - no invalid_request or internal_failure typed state exists anywhere;
    every failure mode in the current system is a Python exception + exit
    code, never a typed result value
disposition: NEW
justification: >
  Genuine semantic overlap exists for "contested" only. The FIB's taxonomy
  is a response-status vocabulary (a request that returns SOMETHING typed
  even on failure); the current system's failure handling is exception-
  based (a request that FAILS TO RETURN at all on the same conditions).
  Converting "raise and exit 1" into "return unsupported_scope: true" is a
  real design change to the emission path, not a relabeling of existing
  data. No shortcut through composition or extraction closes this gap.
```

### 2.7 Advisory routing only (§6.8)

```
requirement: next_capability identifies the KIND of capability needed next;
  never schedules or selects a downstream agent
existing implementation evidence:
  - next_artifact / permitted_sdlc_routes / required_sdlc_artifact /
    selected_route_reason (STEWARD-RULING-SCHEMA-v0.yaml 439-551) — already
    a three-way split (mechanical SET / judgment SELECTION / judgment
    REASON) that is MORE precise than the FIB's own single-field §6.9
    sketch
  - validate_governance.check_ac4_route_contract (736-786) already enforces
    "advisory, not execution": cardinality exactly one, membership in the
    permitted set, and explicitly does NOT enforce WHICH member is chosen
    (746-747) — i.e. the code already refuses to let this field become a
    scheduling instruction
disposition: RETAIN
justification: >
  Not just present but already MORE rigorously separated (permitted-set vs
  selection vs reason, as three fields) than what the FIB's own directional
  sketch proposes as one next_capability field. The advisory-only property
  is enforced by a dedicated, named validator function, not merely
  documented.
```

### 2.8 Transport neutrality (§6.10)

```
requirement: the semantic contract is independent of invocation mechanism;
  v0 needs only an in-process programmatic interface
existing implementation evidence:
  - every substantive capability across all five core modules is a plain
    importable Python function (baseline §8 summary table); there is no
    HTTP, RPC, or MCP anywhere in tools/organism-graph/
disposition: RETAIN
justification: >
  Trivially true today — there is nothing BUT an in-process programmatic
  interface in the current system. §6.10 is automatically satisfied by the
  current architecture and requires zero work to preserve, only discipline
  not to violate it later (which is already an explicit FIB out-of-scope
  item, §8).
```

---

## 3. Machine consumability (P2) and boundary preservation (P4)

```
requirement (P2): no downstream caller parses prose to get authority status,
  human-decision requirement, key findings, evidence references, or
  next_capability
existing implementation evidence:
  - every field P2 names is already a typed schema field on steward_ruling
    (STEWARD-RULING-SCHEMA-v0.yaml, whole file) — no prose parsing is
    required today to consume any of them
disposition: RETAIN
justification: >
  P2 as literally stated is already true of the mechanical+governance tiers.
  The one caveat: the JUDGMENT tier's generative process (§1.2 above) is
  currently produced by an LLM reading prose evidence and writing prose
  reasoning INTO typed fields — the OUTPUT is typed and machine-consumable
  once written, but the PROCESS that writes it is not itself mechanized.
  P2 constrains the artifact's consumability, which already holds; it does
  not constrain how the artifact is produced, which is the §1.2 finding.
```

```
requirement (P4): the API cannot ratify authority, mutate the graph, or
  widen coverage past e3
existing implementation evidence:
  - nx.freeze() (load_graph.py, line 103) — structural, not policy
  - assert_exemplar_scope (validate_governance.py 150-168) — refuses any
    edge but e3 / meaning but meaning-accrual-basis AT RUNTIME, not just in
    docs
  - check_ac3_authority_pin (validate_governance.py 537-576) — rejects any
    non-null authoritative_site lacking a resolvable ratified artifact
disposition: RETAIN
justification: >
  All three P4 guarantees are already structurally enforced, in code, at
  runtime, independent of any SGSL wrapper — a future SGSL wrapper inherits
  these guarantees for free by construction, rather than needing to
  re-implement them.
```

---

## 4. Summary — disposition counts

| Disposition | Requirements landing here |
|---|---|
| **RETAIN** | §6.2 result separation (7/9 categories), §6.5 rejected-evidence auditability, §6.6 authority fields, §6.8 advisory routing, §6.10 transport neutrality, P2 machine consumability (of the artifact), P4 boundary preservation, evaluate_seam's CHECKING direction |
| **ADAPT** | §6.3 per-finding focus_ref uniformity |
| **EXTRACT** | query_governance (envelope-assembly logic, trapped in a 1-entry table), §6.4 derivation provenance (implicit in code, never emitted) |
| **COMPOSE** | trace_authority (optional) |
| **NEW** | evaluate_seam's GENERATING direction (flagged with a structural tension, not just an implementation gap), get_evidence (standalone retrieval-by-id), check_conformance (optional), §6.7 uncertainty taxonomy |
| **DEFER** | none identified — every FIB §7 in-scope item maps to an existing disposition above; nothing in the v0 requirement set was found to be premature for the e3 proof |

**8 requirement-groups evaluated; 0 unclassifiable.**

---

## 5. Decision-gate adjudication

**Verdict: hybrid, and the split is sharp, not diffuse — do not read this as
"a bit of everything."**

For the **Query** and **Evidence** families, and for the **entire result
contract** (result separation, authority fields, human-decision escalation,
advisory routing, transport neutrality, boundary preservation): this is
**Outcome A — the API already substantially exists.**

```text
Org Graph API (queries.py + steward_report.py's mechanical/governance tiers)
      ↓
minor semantic hardening (uniform focus_ref naming; emit derivation
provenance that already exists implicitly; generalize the CURATED_REQUESTS
lookup)
      ↓
SGSL contract (semantic_mediation, wrapping steward_ruling per FIB §14)
```

The FIB's own §6.9 illustrative shape is, in several places, LESS
structurally rigorous than what already exists (e.g. its single
`next_capability` field vs the existing three-way permitted-set/selection/
reason split; its single merged `result` block vs the existing separate
`control_coverage`/`authority_site_facts` blocks). Lane 1 v0, for this
portion, is formalization and exposure work: extract `build_ruling`'s
envelope logic out of its one-entry curated table, wrap `queries.py` and
`validate_governance.py` behind a stable module boundary, and add a thin
`derivation` field at the wrapper layer using information the code already
has and states in its own docstrings.

For the **`evaluate_seam` generative direction specifically** — producing a
NEW route selection / admissibility judgment deterministically from
evidence — this is **Outcome C, and it is the one place SGSL would be a
genuine substantive new layer**:

```text
derive_permitted_sdlc_routes / derive_human_decision_triggers
(deterministic, already exists — RETAIN)
      ↓
[missing: a deterministic mechanism to SELECT one member and justify it]
      ↓
constitutional-graph-steward SKILL.md (LLM prose reasoning)
```

This is not merely "unimplemented" in the ordinary NEW sense — it collides
with an existing, deliberate invariant. The base arc's FIB §10 states route
selection "must not be preordained by any PRD or EXEC," precisely because
it is judgment reserved for the reasoning agent, not the graph. Building a
deterministic `evaluate_seam` that performs this selection would either
contradict that invariant or would have to be scoped narrower than the
FIB's own illustrative examples suggest — covering only what
`derive_permitted_sdlc_routes` already computes (the permitted SET) and
explicitly leaving selection to whatever consumes SGSL's output, exactly as
`next_artifact` already does today. **This is a scope decision for the
eventual PRD/EXEC author, not a fact this investigation can settle**, and
should be surfaced to a human rather than resolved by inference.

**Net effect on Lane 1 sequencing:** the FIB's own §16 sequencing
(`FIB → PRD → EXEC-SPEC → build`) remains correct, but the PRD/EXEC's actual
engineering effort should be weighted accordingly — the overwhelming
majority of it is extraction, composition, and contract-shape hardening
over already-proven, already-tested code (RETAIN/ADAPT/EXTRACT/COMPOSE
account for 7 of 8 requirement-groups above), with exactly one substantive
open design question (evaluate_seam's generative scope) that the PRD must
resolve explicitly before implementation architecture is frozen — consistent
with the FIB's own §5.3 requirement that "the eventual PRD/EXEC must
identify any proposed bespoke... machinery and justify why an established
pattern is insufficient," extended here to: justify, specifically, what
`evaluate_seam` is actually allowed to decide.
