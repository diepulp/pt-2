# FIB — Org-Graph Governance-Control-Plane Retrofit

**Feature class:** Agentic harness improvement / governance infrastructure — *constitution-scope extension*
**Status:** **RATIFIED — 2026-08-12, Vladimir Ivanov (human, sole maintainer).** This FIB changes the constitution's *scope*, reopens a *frozen ruling shape*, and promotes a *new fact class* (ratified decisions as **first-class graph bindings** — bound *into* the graph, never made authoritative *by* it; the ADR corpus stays the source of authority per the map-federation rule §12). None of those may be self-authorized by an agent; this document was a direction for human sign-off, and that sign-off is recorded below.

> ### Ratification record
>
> - **Act:** ratification of this FIB as the **scope authority** for PRD-094 / EXEC-094 (the artifact those documents name as `fib_h`).
> - **Ratified by:** Vladimir Ivanov — human, sole maintainer of this repository.
> - **Date:** 2026-08-12.
> - **Body ratified:** this document as of the 2026-07-29 PATCH-DELTA revision — the ten amendments plus the two consistency edits plus the three second-pass clarifications described in the revision note below. No further edits were made as part of the ratification act.
> - **What this ratifies:** the *scope boundary* — what v0 may contain (§7 exemplar, §9 five-state proof), what it may not (§8), and what sits behind the §13 expansion gate. It licences the build to proceed against that boundary.
> - **What this does NOT ratify:** any authority-site assignment for the theo/accrual meaning; any conclusion about who owns the accrual basis; any §13 item. The represent-vs-decide firewall (§5, ADR-065) is unaffected — ratifying the scope authority is not ratifying an authority site, and the schema re-freeze (§6) remains a **separate** human act, gated at EXEC-094 WS3.
> - **Prior-claim reconciliation (DA-EXEC-094 VER-1):** ADR-064 and ADR-065 (both dated 2026-08-06) asserted in frontmatter that this FIB "was ratified 2026-08-06." No ratification record, revision note, or commit substantiated that claim, and this file's own Status block still read "Proposed" until today. **The recorded ratification date is 2026-08-12 — the date of the act — not 2026-08-06.** Those two ADRs were therefore authored *in anticipation of* this ratification rather than after it; their frontmatter has been corrected to cite this record. That ordering is recorded plainly rather than smoothed over.
**Relationship to the base FIB:** **Extends, does not supersede** `FIB-constitutional-graph-steward.md`. That FIB's Phases 0–4 (organism graph over the SRM → read-only query engine → consumer Steward → one proven ruling) are the **proven substrate** this retrofit consumes. The base FIB §16 expansion gate **opened** on the 2026-07-09 accepted ruling; this retrofit is the **first program formally proposed through that gate** — which is exactly how §16 is meant to open: on a proven ruling, via a new directive, never spun up from a PRD.
**Date:** 2026-07-27
**Authored via:** `agentic-harness-authority` (the teacher/boundary-keeper skill), from the provisional direction `20-plans-briefs/org-graph-retrofit.md` and the motivating RCA `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md`.

**Revision note (2026-07-27):** The governance layer is a *platform pull*. The base FIB §17 names "platform bootstrap drift" — the appetite to "build the graph harness" — as the strongest identified drift vector, and a governance control plane is that appetite made explicit. This FIB is admissible **only because** the substrate ruling is proven; it inherits the base FIB's cardinal rule unchanged: **v0 proves one governance ruling, not a governance platform.** Everything that smells like "build the control plane" before the first governance ruling is proven belongs behind §13 (this FIB's expansion gate).

**Revision note (2026-07-29) — PATCH-DELTA applied (still Proposed).** Ten amendments from `FIB-org-graph-governance-retrofit-PATCH-DELTA.md` were reviewed under `agentic-harness-authority` and incorporated. They sharpen the represent-vs-decide firewall, contain platform drift, and correct modeling fidelity — none pulls a §13/§16 item forward and none resolves a constitutional-identity question. Specifically: (1) decision **lifecycle** and **implementation posture** are now independent dimensions; (2) authority-site facts enter **only** via ratified investigation/review — the graph never discovers them from source; (3) normalized `decision_effect` must be ratified, never inferred from prose; (4) the SDLC route **set** is mechanical and the Steward selects one route from it; (5) the Loyalty invariant is split into three; (6) ADR is **not** preordained as the exemplar outcome; (7) "control-remediation" is a **classification** mapping to existing artifacts, not a new SDLC artifact class; (8) the durable governance **ledger is deferred** until the exemplar proves out — v0 is one bounded exemplar PRD; (9) the ruling shape is restructured accordingly; (10) the proof statement is revised to five distinguishable states with explicit negative constraints. Two consequential edits were made for internal consistency (§1 build-path line reconciled to §15; §9 reconciliation-as-acceptance-test preserved). A second review pass then applied three clarifications: **(i)** `human_decision_required` was widened to a three-clause trigger so a conflict with a *fully ratified* accepted ADR (amendment/superseding required) escalates to a human — the PATCH-9 draft had narrowed this to unratified bindings only and would have missed it (§6); **(ii)** §9 State 1 was relabeled *"accepted decision, incomplete downstream realization — required consumer binding absent (partially_implemented)"* to keep it distinct from State 2 (an implemented path that actively bypasses; `bypassed`) — ADR-039's materialization *was* implemented; **(iii)** the Status block's "graph-authoritative bindings" was corrected to "first-class graph bindings" to avoid implying the graph is the source of authority (map-federation §12: the graph binds external authorities, it never becomes one). **Status at the time of that revision note: a direction awaiting human ratification.** ~~Status is unchanged: this remains a direction awaiting human ratification~~ — **superseded 2026-08-12 by the ratification record in the Status block above.** The scope authority is now ratified. The remaining human gates are **unchanged and still outstanding**: the schema re-freeze (§6) is a separate constitutional act, gated at EXEC-094 WS3; any authority-site binding still requires the human gate (§11/§15) and is **not** granted by this ratification.

---

## 1. Why this FIB exists (and why a PRD cannot carry it)

The base arc proved a Steward that rules over *anatomy*: organs, authored meanings, relationships, invariants, fractures — a structural model built primarily over the Service Responsibility Matrix. The Loyalty decay genealogy (`LOYALTY-DECAY-GENEALOGY-RCA.md`) shows anatomy alone is insufficient. LoyaltyService did not fail from bad design; it failed from an **unenforced** one: the core invariant (`balance = SUM(ledger)`, and by extension *one theo, one settlement*) lived only in prose, with **no constraint, trigger, fitness function, or contract test** across the sites that could reject a divergent second source. Under MVP pressure the organism answered every new need by **adding a second place to compute or settle the fact**, and the standing deferral each time was *reconcile it back to the owner* — a deferral nothing ever forced. The root cause, in the RCA's words, is **point-of-need authority accretion under a missing-control substrate**.

The missing link is not knowledge; it is **machine-readable connective tissue** between:

```text
ownership → architectural decision → invariant → required control → implementation evidence → SDLC gate
```

Extending the graph to carry that tissue is a **constitution-scope change**, and only a FIB can make it:

- **It redefines root scope.** The base FIB scopes the graph as *anatomical over the SRM*, holding ADRs as **evidence paths only** (`evidence: docs/adr/ADR-039.md#...`). This retrofit promotes ratified decisions to **first-class decision-binding facts**. A PRD operates *inside* an established FIB envelope; it cannot expand what the graph is *about*.
- **It reopens a frozen contract.** The steward-ruling shape was frozen and validated (schema ↔ golden GREEN, `09cf561f`). This retrofit amends it (adds governing-decisions → control-coverage → required-SDLC-artifact). Re-freezing a constitutional contract is a FIB act.
- **It introduces a new fact class and multiple constitutional-identity decisions** — whether ADRs become authoritative nodes, what an "authority site" is and who may assert it, what "control coverage" resolves to. Per the human-authority boundary (§11), *whether a new fact class exists* is a human decision, not a PRD assumption.

A PRD therefore cannot *carry* this program: the scope redefinition, the frozen-contract re-freeze, and the new-fact-class admission are FIB-level, human-ratified acts. The **build**, however, is deliberately contained — v0 is **one bounded exemplar PRD → EXEC → one governance ruling → human efficacy review** (§15). A durable multi-phase governance ledger is *not* a v0 prerequisite; it is deferred until the exemplar proves useful (§15, PATCH-8).

---

## 2. Problem

Structural ownership tells you *who owns what*. It does not tell you:

- which **frozen decision** governs a meaning, relationship, or invariant, and whether that decision is `accepted / implemented / bypassed / superseded`;
- whether an invariant that the constitution *asserts* is actually **enforced** by an executable or reviewable control, or is prose-only (a **control gap**);
- whether a proposed change introduces a **competing author** for a canonical derived fact — the precise mechanism the RCA identifies (theo computed in ≥4 sites; accrual settled in a separate fire-and-forget transaction; two "point value" constants; three snapshot constructors);
- which **SDLC artifact** a proposed change requires next (conform / implement / expose-gap / conflict / amend / investigate).

Because none of these links was machine-readable, later work could bypass prior authority without tripping a gate, and missing recovery/integrity states let failures stay invisible (`closed+accrued`, `closed+failed`, `closed+never-attempted` are on-disk identical — RCA Fracture B). The RCA §7 states the missing control class *is* the **fitness-function / policy-as-code** posture the base arc "gestures at but explicitly defers behind the FIB §16 expansion gate." This FIB proposes the bounded, read-only, *representational* half of that posture — never the runtime-enforcement half.

---

## 3. Direction — a federated governance control plane

Retrofit the organism graph so it **binds three authorities without duplicating their prose**:

```text
SRM            → who owns what            (anatomical authority — unchanged, base arc)
Ratified ADRs  → what was decided,        (constitutional memory — NEW binding layer)
                 constrained, rejected,
                 superseded
SDLC taxonomy  → which artifact / review  (procedural authority — NEW routing layer)
                 / gate is required next
```

The graph is **connective tissue, not a warehouse.** Each authority remains the source of truth for its own facts; the graph stores **normalized bindings** (stable path + ID + status + decision-effect) and lets the Steward *cite* them. This preserves the base FIB's **map-federation rule** ("one fact, one file"): the graph never becomes a second copy of the ADR corpus, the SRM, or the SDLC taxonomy — a governance split-brain would violate the very disease this arc exists to prevent.

---

## 4. The non-negotiable invariant (carried byte-consistent, plus one added surface)

The four-line invariant is **unchanged** and remains authoritative across every layer:

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```

This retrofit adds **one governance surface** to the invariant — a direct encoding of the RCA's root cause and the direction's guardrail §6:

```text
A control is not "present" because it is represented.
The graph binds an invariant to its REQUIRED controls and to the EVIDENCE those controls exist;
a required control without bound, resolvable evidence is a visible CONTROL GAP, never a satisfied control.
```

The graph reports **binding-present**, not **binding-correct**. Asserting a control *works* is a review obligation the ruling **cites and routes**, never a conclusion the graph draws. Any capability that would let the graph declare an invariant "controlled" merely because a `required_controls` list is populated **breaks this surface** and is the finding.

---

## 5. New graph capabilities — and the represent-vs-decide firewall

The single most important boundary in this retrofit: **the graph REPRESENTS human-ratified governance decisions and DETECTS deviations from them; it never DECIDES a governance question.** Each capability below is admitted only in its representational/detective form; its deciding form routes to a human (§11).

### 5.1 Decision bindings (constitutional memory)

Each important meaning, relationship, or invariant may cite the frozen decisions that govern it — by binding, not by copy:

```yaml
governed_by:      [ADR-039]                        # stable ID + repo path
decision_binding:
  decision_lifecycle:                               # PATCH-1: lifecycle is one dimension…
    status:         accepted                         #   accepted | superseded | withdrawn
    superseded_by:  null
  implementation_posture:                           # …conformance is an INDEPENDENT dimension
    status:        [implemented, bypassed]           #   not_implemented | partially_implemented | implemented | bypassed
  normalized_effects:
    - id:        theo_materialized_at_close          # a ratified, normalized governance fact
      ratified_by: ADR-039
      evidence:  docs/adr/ADR-039.md#close-time-materialization
```

**Lifecycle ≠ conformance (PATCH-1).** A decision's *lifecycle* state (is it still standing?) and its *implementation posture* (is it enforced, and where?) are independent. A single decision may be simultaneously `accepted`, `implemented` in one path, and `bypassed` by another — the RCA's exact disease. ADR-039 **must** be represented with this split; a flat single-status enum cannot express the fracture and is inadmissible.

**Normalized effects are ratified, never inferred (PATCH-3).** `normalized_effects[]` is a set of governance facts and **must not be inferred by the Steward or graph engine from ADR prose.** Each effect enters only via one of: an explicit machine-readable block in the ADR; a human-approved decision-binding registry; or a human-approved graph amendment citing the ADR source path and anchor. The graph *consumes* normalized effects; it does not *author* them.

- **Allowed (represent/detect):** store a ratified decision's lifecycle status and ratified effects; detect `accepted-not-implemented`, `accepted-implemented-but-bypassed`, `superseded`, `withdrawn`.
- **Forbidden (decide):** author, amend, or supersede an ADR; infer a decision's *effect* from prose; declare a decision "accepted" absent a ratifying artifact. → §11.

### 5.2 Control obligations (enforcement bindings)

A constitutional invariant declares how it is enforced, and the graph checks whether each declared control has **bound, resolvable evidence**:

```yaml
required_controls:
  - admission_rule
  - contract_test
  - runtime_integrity_check
  - recovery_path
control_evidence:                 # each entry resolves to a repo path or is a GAP
  contract_test: null             #   ← control gap (per §4 governance surface)
```

- **Allowed:** report `declared_controls`, `bound_evidence` (path present), `unbound_controls` (gaps).
- **Forbidden:** claim a bound control is *effective* (that a contract test actually conserves the invariant); execute or simulate any control (**runtime enforcement is §13-deferred**). The graph is a coverage map, not a test runner.

### 5.3 Authority-site constraints (targets point-of-need accretion directly)

For a canonical derived meaning, the graph distinguishes the four sites — **as ratified by a human decision it binds to**:

```yaml
authority_site:
  canonical_author:        loyalty-service      # ratified; the sole owner of the settled fact
  permitted_consumer:      [player360-service]  # may read the owner's value
  permitted_estimate:      [rating-slip-preview] # non-authoritative live estimate, clearly labeled
  prohibited_competing_author: true              # any new site that mints/settles the fact is a violation
  ratified_by: ADR-039
```

- **Allowed:** cite a ratified authority-site; **detect** a proposed change that introduces a *competing author* for a meaning whose site is ratified (this is the RCA's exact failure — a "second mouth").
- **Forbidden:** **assign** the authority-site where none is ratified; adjudicate which of two existing sites "should" be canonical. → §11 (this is `which organ owns a meaning` — always a human decision).

**Provenance of authority-site facts (PATCH-2).** The graph does **not** discover authority sites from source code. An authority-site fact — canonical author, permitted consumers/estimates, and any recorded competing sites — enters the graph **only after** it has been established by a human-ratified investigation, an accepted architecture review, or another ratified governance artifact. The control flow is strictly:

```text
investigation establishes observed authority sites
  → human ratifies the finding
     → graph records the binding
        → Steward mechanically applies it during admission
```

The graph may detect a proposed change that *conflicts* with a **ratified** authority-site binding. It may **not** infer current code ownership or competing authors directly from repository topology — that is code-discovery, which the graph was never designed for and which remains §13-deferred (GitNexus/runtime drift). The RCA's four theo sites enter as ratified findings of the loyalty-accrual audit, not as graph observations.

### 5.4 SDLC routing (procedural authority)

SDLC routing is split across the two tiers (PATCH-4). The taxonomy determines the **permitted route set mechanically**; the Steward **selects and explains exactly one route from that set** and may never choose a route outside it.

```yaml
mechanical:
  permitted_sdlc_routes: [PRD, ADR, investigation, no_action]   # derived from the facts above
judgment:
  selected_sdlc_route:                                          # one member of the permitted set
  route_reason:
```

The permitted set is derived from `implementation_posture`, `control_coverage`, and detected conflict/competing-author facts:

```text
conforms to existing accepted decision        → permitted: [no_action, PRD]     (implement-under-decision)
accepted decision, missing implementation     → permitted: [PRD]                (ADR is NOT reopened by default)
ratified invariant, missing control evidence  → permitted: [PRD, investigation] (control-remediation, see below)
conflicts with an accepted/frozen ADR         → permitted: [ADR, investigation] → HUMAN  (PRD mechanically excluded)
unratified / contested authority              → permitted: [ADR, investigation] → HUMAN
```

**"control-remediation" is a classification, not a new artifact class (PATCH-7).** For v0 it names *why* a route was selected and maps onto an **existing** authorized artifact — it never introduces a new permanent SDLC artifact class (that would be a taxonomy change requiring separate human ratification, out of scope here):

```yaml
control_remediation_mapping:
  implementation_missing:                    PRD
  executable_control_missing:                PRD
  security_or_integrity_boundary_unclear:    investigation
  frozen_decision_conflict:                  ADR
```

- **Allowed:** derive the permitted route set from the mechanical facts; select one route and give a `route_reason`.
- **Forbidden:** select a route outside the mechanically-permitted set; *resolve* a conflict with a frozen ADR, or write the amending/superseding decision. A conflict or an investigation verdict on a **contested** binding routes to a human. The Steward "must not interpret every governance document freely" (direction §4) — it consumes normalized bindings and cites source paths.

---

## 6. The amended Steward ruling shape (re-frozen by this FIB)

The ruling **expands** while preserving both the **mechanical/judgment tier split** and the **reproducibility spine**. New fields are marked **[NEW]**; every base field is carried forward.

```yaml
steward_ruling:
  # --- reproducibility spine (carried, unchanged) ---
  request:
  request_mapping:            curated_v0
  graph_version:
  graph_artifact_sha:
  traversal_evidence:         # the paths are the justification

  # --- MECHANICAL tier (graph-sourced, evidence-bound, never skill-authored) ---
  affected_organs:
  affected_edges:
  affected_meanings:
  implicated_invariants:
  known_fractures:
  observed_sibling_hazards:
  regulation_scalars:         # authority_status, temporal_posture, obligation_status,
                              # failure_visibility, recovery_owner
  governing_decisions:        # [NEW] per decision — lifecycle + posture split (PATCH-1/9)
    - decision_id:
      decision_lifecycle:     #   status: accepted | superseded | withdrawn
        status:
        superseded_by:
      implementation_posture: #   status[]: not_implemented | partially_implemented | implemented | bypassed
        status: []
      normalized_effects: []  #   ratified effects only (PATCH-3) — never prose-inferred
      evidence:
  control_coverage:           # [NEW] per invariant (PATCH-5) — never collapsed into one result
    - invariant_id:
      required_controls: []
      bound_evidence: {}      #   control → resolvable repo path
      control_gaps: []        #   required controls with no bound evidence (§4 governance surface)
  authority_site_facts:       # [NEW] ratified sites only (PATCH-2)
    - meaning_id:
      provenance:             #   human_ratified_investigation | accepted_decision | architecture_review
      canonical_author:
      permitted_consumers: []
      permitted_estimates: []
      observed_competing_sites: []  # recorded BY the ratified investigation — not graph-discovered
      evidence:
  permitted_sdlc_routes: []   # [NEW] mechanical route set (PATCH-4): subset of {PRD, ADR, investigation, no_action}
  human_decision_required:    # DERIVED true iff ANY of (backend-enforced):
                              #   (a) authority is contested or unratified; OR
                              #   (b) the change conflicts with an accepted/frozen decision (amend/supersede required)
                              #       — TRUE even when the authority is fully ratified; OR
                              #   (c) the permitted route set excludes implementation, admitting only {ADR, investigation}

  # --- JUDGMENT tier (skill reasons and overwrites; requires_skill_judgment valid here only) ---
  human_decision_reason:
  required_sdlc_artifact:     # [NEW] the Steward's bounded SELECTION from permitted_sdlc_routes (PATCH-4)
  selected_route_reason:      # [NEW] why that route, within the mechanically-permitted set
  admissibility:
    decision:                 # admit | admit_with_containment | requires_decision | defer
    admitted_scope:
    explicit_exclusions:      # deferred scope boundaries (organs/slices not admitted)
    containment:              # dangerous actions forbidden INSIDE the admitted scope
  next_artifact:              # FIB | scaffold | ADR | PRD | investigation | no_action
```

**Tier discipline is preserved:** `governing_decisions`, `control_coverage`, `authority_site_facts`, and `permitted_sdlc_routes` are **mechanical** — graph lookups over ratified bindings, never reasoned into existence. The **route selection** (`required_sdlc_artifact` / `selected_route_reason`) and admissibility are **judgment**; the selection must be a member of the mechanically-derived `permitted_sdlc_routes` (PATCH-4). `human_decision_required` stays backend-derived so the §11 escalation cannot be silently skipped. It fires on **any** of three triggers: **(a)** contested or unratified authority; **(b)** a conflict with an accepted/frozen decision that requires amendment or superseding — this holds **even when the conflicting authority is fully ratified**, because amending a frozen ADR is a §11 human act regardless of ratification state; or **(c)** a permitted route set that excludes implementation and admits only `{ADR, investigation}`. Trigger (b) is the one an earlier draft omitted: a ratified-but-conflicting decision is *not* an unratified binding, yet still routes to a human.

> **Schema-freeze note.** The base ruling schema is `additionalProperties: false` and admits none of these keys; this FIB **re-freezes** that contract to add them (§1, "reopens a frozen contract"). Unlike the base-arc build-time workaround (DEC-BUILD-1, which carried provenance as inline comments precisely *because* the schema could not be amended in-EXEC), these fields must be added to the schema **formally** — a re-freeze, not a comment. That re-freeze is a human-ratified act, part of the exemplar PRD/EXEC, not something the Steward or this authority self-authorizes.

---

## 7. Scope — governance-retrofit v0 (in scope)

**One bounded exemplar, one governance ruling.** v0 proves the connective tissue on a single, already-diagnosed fracture:

- Bind **ADR-039** (close-time theo materialization) to the theo/accrual meanings and the close→accrue obligation, using the lifecycle/posture split (PATCH-1): lifecycle `accepted`, posture recording that it is `implemented` on the materialization path yet `bypassed` where the mint recomputes.
- Represent the **ratified** canonical theo authority (provenance = the loyalty-accrual audit finding, PATCH-2), and **detect a proposed change that conflicts** with it — i.e. a change that would mint/settle theo at a new site. The RCA's existing competing sites (recomputing mint; fire-and-forget settlement in a separate transaction) enter as *recorded* investigation findings; the graph does **not** discover them from code.
- Split the exemplar into **three distinct invariants** (PATCH-5), each with its own `required_controls`, `bound_evidence`, `control_gaps`, and `recovery_owner` — never collapsed into one control-coverage result:
  - `inv-one-theo-authority` (spatial authority — one canonical theo author; all other sites consume or estimate);
  - `inv-durable-close-to-accrual-obligation` (temporal obligation — every eligible close creates a durable, recoverable accrual obligation);
  - `inv-ledger-balance-conservation` (derived-state conservation — current balance equals the append-only ledger sum).
  Report the **control gaps** the RCA §7 enumerates against the invariant each belongs to (no conserving invariant, no reconciliation test, no `settlement_state`, no recurring sweep).
- Emit **one amended governance ruling** for a curated request that reconciles with the RCA's root cause (§5) and missing-control class (§7).
- **Read-only. Bindings by stable path/ID/status/effect only. No SDLC corpus ingestion. No control execution. No code-topology discovery of authority sites.**

Near-zero-cost guardrail additions to the *existing* graph artifact (the new binding fields on e3) are admitted here as descriptive metadata the Steward cites — consistent with the base FIB's "research items enter v0 only as near-zero-cost guardrails" rule.

---

## 8. Out of scope

- Ingesting the full ADR corpus or the SDLC taxonomy as nodes (bind by path/ID/status only).
- **Executing** any control — running contract tests, integrity checks, or fitness functions (the graph is a coverage *map*; execution is §13).
- CI enforcement of control coverage or governance rulings (inherits base FIB out-of-scope; §13).
- Automatic ADR amendment, superseding-decision authoring, or remediation-artifact generation.
- Any **authority-site auto-assignment** or ownership adjudication (§11).
- Expansion beyond the one theo/accrual exemplar — a second fracture, a second domain, or the full ADR/invariant register.
- Turning the graph into a code-topology or document-search engine.
- Everything already out-of-scope in the base FIB (Neo4j, RAG/embeddings, MCP server, LinkML, worker-graph generation, etc.) — unchanged.

---

## 9. The exemplar and its five-state proof

Use the Loyalty **theo/accrual** fracture (RCA Fractures A + B) as the first bounded exemplar. The retrofit **succeeds** iff the graph and Steward can mechanically distinguish these **five** states (PATCH-10) and route each correctly — with routing conditioned on the *resolved posture*, never a preordained outcome (PATCH-6):

```text
1. accepted decision, incomplete downstream        → ADR-039 IS implemented (theo is materialized at close); the required
   realization — required consumer binding absent     consumer binding was never built, so a path never consumes it
   (posture: partially_implemented)                   → PRD / implementation remediation  (ADR-039 NOT reopened)
2. accepted decision, implemented in one path      → materialization exists yet the mint actively RECOMPUTES; an implemented
   but BYPASSED in another (posture: bypassed)        path bypasses the canonical connection
                                                     → control-remediation route under existing authority (PRD) + containment
3. ratified invariant, MISSING control evidence    → one-theo / durable-obligation / ledger-conservation asserted, controls unbound
                                                     → reveals-missing-enforcement; control gaps listed (never "controlled")
4. proposed COMPETING authority vs a RATIFIED site  → a proposed change that mints/settles theo at a new point
                                                     → prohibited-competing-author → reject / route under existing authority
5. genuinely UNRATIFIED / contested authority       → no ratifying artifact resolves the owner
                                                     → ADR or investigation → HUMAN (no owner invented)
```

States 1–4 route to work *under existing authority* — an accepted decision is **not** reopened merely because enforcement is missing (PATCH-6); an ADR is required only at state 5, where constitutional authority is genuinely unresolved, conflicting, or needs amendment. The routing must be produced **without** inventing an owner, reopening a valid accepted decision unnecessarily, claiming a control works because it is represented, discovering code facts the graph was never designed to discover (PATCH-2), or introducing a new SDLC artifact class (PATCH-7).

The proof itself is the **reconciliation** of this governance ruling against `LOYALTY-DECAY-GENEALOGY-RCA.md` §5 (root cause) and §7 (missing-control class), and against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 (the base arc's oracle) — human-accepted. That comparison *is* the acceptance test, exactly as the base arc's ruling was proven against the human loyalty-accrual audit.

---

## 10. Success criteria

- Binds ADR-039 to the theo/accrual meanings with a correct lifecycle status **and** implementation posture (accepted; implemented-on-one-path-but-bypassed).
- Detects a **proposed** competing author against the ratified theo site — **without inventing** the canonical owner and **without discovering** the existing sites from code (they enter as ratified investigation findings).
- Reports the RCA §7 control gaps as `control_gaps` **per invariant** across the three split invariants, and **does not** claim any invariant is controlled.
- Produces exactly one amended governance ruling carrying `governing_decisions`, `control_coverage`, `authority_site_facts`, `permitted_sdlc_routes` + the selected `required_sdlc_artifact`, plus the carried reproducibility spine.
- Routes only **genuinely contested or unratified** authority to a human, with no owner invented; the next artifact is **conditioned on the resolved posture** (PATCH-6) — implementation-only gaps → PRD/remediation under existing authority; conflicting/unratified authority → ADR or investigation, human required. It does **not** preordain `[ADR]`, and it does **not** reopen a valid accepted decision merely because enforcement is missing.
- Reconciles with RCA §5/§7 and the base oracle on all predicates; produces a **smaller, safer** remediation scope than feature-first analysis.
- Read-only proven; no control executed; no SDLC corpus ingested; no authority-site discovered from code; no new SDLC artifact class introduced.

---

## 11. Human authority boundary (§15 of the base FIB, extended)

The Steward may classify ambiguity. It may **not** resolve constitutional or governance ambiguity by invention. It pauses and routes to a human when a proposed change asks:

- which organ owns a meaning — including **assigning an authority-site** where none is ratified;
- whether a **new fact class** exists (e.g. a new class of ratified decision or control);
- whether a field has active business semantics;
- whether one bounded context may write another's state;
- whether durability or atomicity is required;
- whether a deferred organ should be pulled forward;
- **whether to amend, supersede, or override a frozen ADR** (conflict route);
- **whether a governance binding is authoritative** when no ratifying artifact resolves it (investigation route).

Human decision remains the authority for organism identity **and** for governance amendment. The Steward preserves and *applies* those decisions once made; it never *makes* them.

---

## 12. Guardrails

- **No corpus ingestion.** Reference authoritative artifacts by stable path, ID, status, and decision-effect — never by copying prose.
- **Not a search or topology engine.** No embeddings, no code-graph import, no function-level modeling.
- **No "controlled because represented."** A populated `required_controls` list is a *claim*, not a *control*; every control claim must resolve to executable or reviewable evidence, else it is a gap (§4).
- **Map federation holds.** ADRs, the SRM, and the SDLC taxonomy remain their own single sources of truth; the graph binds, never duplicates — no governance split-brain.
- **Human authority over contested ownership and constitutional amendment** is absolute (§11).
- **Platform appetite is contained.** Anything with its own build surface (runtime enforcement, CI, corpus ingestion, multi-domain) goes behind §13 — the gate opens on a proven governance ruling, not on completed infrastructure.
- **The metaphor is not licence.** Every new binding names its ratifying artifact and its evidence path; poetic-but-unresolvable governance modeling is itself a finding.

---

## 13. Deferred future capabilities (this retrofit's expansion gate)

**Expansion gate:** nothing in this section may begin until the §9 exemplar proof is met — one governance ruling produced, reconciled against the RCA and the base oracle, and accepted by human review. References to these are permitted **only as explicit exclusions**; none may be opened, scaffolded, or authorized from within this arc.

- **Control *execution*** — running contract tests / integrity checks / fitness functions and reporting pass/fail (v0 reports binding-presence only).
- **CI enforcement** of control coverage and governance rulings on PRs touching constitution or migration files.
- **Full ADR / SDLC-taxonomy ingestion** and register re-keying to organism-graph IDs.
- **Automatic remediation-artifact generation** and superseding-decision drafting (human-authored, pipeline-transcribed only).
- **Multi-fracture / multi-domain expansion** beyond the theo/accrual exemplar.
- **Runtime / GitNexus drift detection** binding declared authority to observed cross-context imports (inherited base FIB §16).
- **Worker-graph generation** from a governance ruling (inherited; gated on ≥3 manually-consumed governance rulings).

---

## 14. Risks

- **Meta-governance metastasis** — the control plane becomes a large planning layer that blocks work without improving outcomes. *Mitigation:* one exemplar, one useful ruling, measured against a known failure case (the RCA).
- **Platform bootstrap drift** — the base FIB's strongest drift vector, sharpened here: CI, runtime enforcement, corpus ingestion are each sensible and collectively pull effort into "build the control plane" before one governance ruling exists. *Mitigation:* §9 is the only v0 deliverable; anything with a build surface is §13.
- **False control (the RCA's own disease, recursed)** — claiming an invariant is controlled because a `required_controls` list is populated. *Mitigation:* §4 governance surface — binding-present ≠ binding-correct; gaps are visible; effectiveness is cited, never concluded.
- **Authority capture** — the Steward assigning authority-sites or resolving ADR conflicts. *Mitigation:* §5 represent-vs-decide firewall + §11 human boundary + backend-derived `human_decision_required`.
- **Governance split-brain** — the graph duplicating the ADR corpus / SRM / SDLC taxonomy and drifting from them. *Mitigation:* §12 map-federation; bind by path/ID/status only.

---

## 15. Build path and routing (NOT a single PRD)

This is a multi-decision, constitution-scope program, but its **v0 build is deliberately contained** (PATCH-8). On human ratification of this FIB, it proceeds:

```text
FIB (this doc, ratified)
  → one bounded exemplar PRD   (the theo/accrual exemplar only — §7 scope)
     → EXEC-SPEC               (workstreams)
        → build-pipeline execution + human gates
           → one amended governance ruling
              → human efficacy review
```

**The durable governance phase ledger is NOT a v0 prerequisite.** A standing `ORG-GRAPH-GOVERNANCE-LEDGER` that sequences multiple phases may be introduced **only after** the exemplar proves that (a) the amended ruling is useful, (b) the new bindings materially improve admission, (c) the routing logic is sound, and (d) continued multi-phase work is justified. Standing up a multi-phase ledger before one governance ruling exists is the platform-bootstrap drift this FIB's §14 names as its strongest vector — so the ledger sits behind the efficacy review, not in front of it.

Routing (per `agentic-harness-authority`):

| Concern | Route to |
|---|---|
| Ratifying this FIB / any authority-site or ADR-conflict decision | **a human** (§11) |
| Sequencing phases, drafting per-phase PRD/EXEC | `feature-pipeline` → `build-pipeline` |
| Naming/classifying the theo/accrual fracture, its cure-pattern | `split-brain-authority` |
| Whether the exemplar is *propagated* / which domain next | `system-canon-propagation-authority` |
| Financial fact classes, outbox transport, surface contract | `financial-model-authority` |
| Producing an actual governance ruling for a request | `constitutional-graph-steward` (worker) |
| Scope/§13-gate questions, ruling-shape interpretation | `agentic-harness-authority` (this authority) |

---

## 16. References

- **Direction:** `docs/00-vision/agentic-loop/agentic-harness/20-plans-briefs/org-graph-retrofit.md`
- **Motivation (empirical case):** `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` (§5 root cause, §7 missing-control class)
- **Base FIB (extended, not superseded):** `00-authority/FIB-constitutional-graph-steward.md`
- **Phase ledger (base arc, gate-passed):** `00-authority/ORG-GRAPH-PHASE-LEDGER-001.md`
- **Static/dynamic directive + ruling shape:** `00-authority/static-dynamic-graph-directive.md`
- **Base oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Frozen ruling contract + accepted terminal ruling:** `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`, `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
- **ID authority:** `40-deliverables/ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md` §1
- **Term / write ownership:** `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md`, `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md`

> **One line:** this FIB extends the proven Steward from *anatomy* to *governance* — binding ratified decisions, control obligations, authority-sites, and SDLC routing into the graph as **read-only connective tissue** — while holding every base invariant: static authority, dynamic access, a consumer Steward, no agent owning identity, and now *no control claimed without evidence*. It proves one governance ruling on the theo/accrual fracture, and stops at a human handoff.
