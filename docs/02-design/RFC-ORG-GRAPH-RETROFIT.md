---
id: RFC-ORG-GRAPH-RETROFIT
title: "RFC: Org-Graph Governance-Control-Plane Retrofit (v0 theo/accrual exemplar)"
status: Draft — Candidate Scope Gate pending
owner: Vladimir Ivanov
date: 2026-08-06
scope_authority: "FIB-org-graph-governance-retrofit.md (ratified 2026-08-06)"
design_authority: agentic-harness-authority   # per FIB §15 routing (NOT lead-architect)
scaffold_ref: docs/01-scaffolds/SCAFFOLD-ORG-GRAPH-RETROFIT.md
boundary_ref: docs/20-architecture/specs/org-graph-retrofit/FEATURE_BOUNDARY.md
---

# RFC: Org-Graph Governance-Control-Plane Retrofit (v0 theo/accrual exemplar)

## 1. Context

The base Constitutional Graph Steward arc (Phases 0–4, gate-passed 2026-07-09) proved a Steward that rules over **anatomy** — 17 organs, 34 edges, 8 fractures — mirrored from the SRM. Its one accepted terminal ruling (`steward-ruling-loyalty-accrual-final-v0.yaml`, `admit_with_containment`) routed the contested `meaning-accrual-basis` authorship to a human (`next_artifact: [ADR]`, no owner named) and held every invariant.

The RCA (`LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7) shows anatomy alone is insufficient: LoyaltyService failed not from bad design but from an **unenforced** one — `balance = SUM(ledger)` and *one theo, one settlement* lived only in prose, with no constraint/trigger/fitness-function/contract-test to reject a divergent second source. The ratified FIB extends the graph to carry the missing **machine-readable connective tissue**:

```
ownership → architectural decision → invariant → required control → implementation evidence → SDLC gate
```

This RFC proposes the design for the **v0 exemplar** only: bind that tissue onto the one already-diagnosed fracture (edge **`e3`**, RS→Loyalty accrual), read-only and representational.

**As-built anchors this RFC binds to (not the FIB's illustrative slugs):**
- Exemplar edge is **`e3`**: `from: loyalty-service` (consumer) → `to: rating-slip-service` (producer); `regulation.status: absent`; `authority_owner: contested`; `recovery_owner: null`; `fractures: [f-1, f-2]`; meaning `meaning-accrual-basis`.
- The ruling schema `STEWARD-RULING-SCHEMA-v0.yaml` is `additionalProperties: false`.
- **DEC-BUILD-1 precedent:** the base arc carried `direct_graph_evidence` as *inline YAML comments* because the schema could not be amended in-EXEC. FIB §6 **overturns** that workaround for the governance fields — they must be added *formally*.

## 2. Scope & Goals

**In scope (FIB §7):** one bounded theo/accrual exemplar; bind ADR-039 §D3 (close-time theo materialization) to the accrual meaning with the lifecycle/posture split; represent theo authority-site facts *as ratified* (see the finding in §6/Decisions); split the exemplar into three invariants with per-invariant control gaps; emit **one** amended governance ruling. Read-only; bind by stable path/ID/status/effect; no corpus ingestion; no control execution; no code-topology discovery.

**Goals:** the amended ruling mechanically distinguishes the FIB §9 five states and reconciles — human-accepted — against RCA §5/§7 and the base oracle, producing a **smaller, safer** remediation than feature-first analysis.

**Non-goals:** carried verbatim from the scaffold (§3) / FIB §8.

## 3. Proposed Direction

Consistent with `selected_transport = none_no_domain_transport` (no runtime path — this authors governance artifacts only), the direction is three additive, representational changes:

**3.1 `e3` binding metadata (graph artifact).** Add descriptive fields on the existing `e3` block — `governed_by`, `decision_binding` (the lifecycle/posture split), `required_controls`, `control_evidence`, `authority_site` — as near-zero-cost guardrail metadata the Steward *cites* (FIB §7). Bindings carry stable path + ID + status + effect only.

**3.2 Candidate ruling-schema amendment (formal re-freeze — human-gated).** Prepare a *candidate* `STEWARD-RULING-SCHEMA-v0.yaml` adding the mechanical-tier fields `governing_decisions`, `control_coverage`, `authority_site_facts`, `permitted_sdlc_routes`, and the judgment-tier `required_sdlc_artifact` / `selected_route_reason`; and widen `human_decision_required` from the single `authority_status == contested` trigger to the three FIB §6 triggers. The candidate does **not** become authoritative until the human re-freeze gate (FIB §6). *This overturns DEC-BUILD-1's comment-form for these fields.*

**3.3 `steward_report.py` mechanical emission.** Emit the new mechanical-tier fields as graph lookups over the ratified bindings (never reasoned into existence); route selection and admissibility remain judgment-tier. `human_decision_required` stays backend-derived over the three triggers so the §11 escalation cannot be skipped.

## 4. Detailed Design (tier discipline)

| Ruling field | Tier | Source |
|---|---|---|
| `governing_decisions[]` (decision_lifecycle + implementation_posture + normalized_effects + evidence) | **mechanical** | graph lookup over ratified `decision_binding` on e3 |
| `control_coverage[]` (per invariant: required_controls, bound_evidence, control_gaps) | **mechanical** | graph lookup; **binding-present, never binding-correct** (FIB §4) |
| `authority_site_facts[]` (provenance, authoritative_site, authority_status, permitted_consumers/estimates, observed_competing_sites) | **mechanical** | ratified findings only (FIB §5.3 PATCH-2) |
| `permitted_sdlc_routes[]` (subset of {PRD, ADR, investigation, no_action}) | **mechanical** | derived from posture + coverage + conflict facts (FIB §5.4) |
| `human_decision_required` | **mechanical (derived)** | true when a **constitutional** decision is genuinely needed (see §4.1) — narrower than FIB §6 trigger (c) |
| `required_sdlc_artifact` / `selected_route_reason` | **judgment** | governance **classification** — the route selected from `permitted_sdlc_routes` (see §4.2) |
| `next_artifact` | **judgment** | concrete **pipeline handoff** — distinct from `required_sdlc_artifact` (see §4.2) |
| `admissibility.*` | **judgment** | Steward reasons and overwrites |

Lifecycle ≠ conformance (PATCH-1): ADR-039 is `accepted` (lifecycle) yet `[implemented, bypassed]` (posture) — implemented on the materialization path, bypassed where the mint recomputes. A flat single-status enum cannot express the fracture and is inadmissible.

### 4.1 `human_decision_required` — tightened to genuine constitutional need

FIB §6 trigger (c) ("the permitted route set excludes implementation, admitting only `{ADR, investigation}`") is **too broad** — a route set can exclude implementation for reasons that require *deferment*, not *constitutional human judgment*. This RFC narrows the derivation:

```text
human_decision_required = true WHEN:
  - authority is contested or unratified; OR
  - a frozen-decision conflict requires amendment or supersession; OR
  - ownership or constitutional semantics must be established.
Other non-implementation outcomes simply produce  admissibility.decision = defer  (NOT a human escalation).
```

> **⚠ FIB reconciliation flag.** This narrows FIB §6 trigger (c). Because the ruling-shape re-freeze (D-1) is a human-ratified act, this narrowing must be reconciled *into* the §6 re-freeze text at Phase 4 — it is a refinement of the ratified FIB's mechanical contract, directed by the human authority (2026-08-06), not a silent divergence. Recorded so the re-freeze and the FIB agree.

### 4.2 `required_sdlc_artifact` vs `next_artifact` — distinct roles, no drift

The two fields have separate jobs and must not collapse into one:

| Field | Role | Example |
|---|---|---|
| `required_sdlc_artifact` | governance **classification** — the route selected from `permitted_sdlc_routes` | `investigation` |
| `next_artifact` | concrete **pipeline handoff** — the actual thing produced next | `ADR-candidate-scope-manifest` |

`required_sdlc_artifact` answers *"what class of governance response does this need?"*; `next_artifact` answers *"what does the pipeline hand off right now?"* Keeping them separate prevents one silently standing in for the other.

### 4.3 Fail-closed on invalid bindings — no admissibility on malformed input

Missing bindings are a visible gap (§4 governance surface). A binding that *exists but is malformed or contradictory* is a **validation failure**, not a gap — the ruling must fail closed:

```text
unresolvable evidence path                         →
invalid lifecycle/posture combination              →   ruling VALIDATION FAILURE
selected route outside the permitted set           →   → NO admissibility decision emitted
missing provenance for an authority-site fact      →
```

The Steward never emits an `admissibility.decision` over invalid mechanical input — it stops and surfaces the validation error. (A gap says "the control is absent"; a validation failure says "the input itself is untrustworthy.")

### 4.4 Version compatibility — the ruling proves graph and schema are the same retrofit version

Because both the graph artifact and the ruling schema change in this retrofit, every ruling must prove all three move together:

```yaml
# Version labels (human-readable, useful) …
graph_schema_version:
ruling_schema_version:
governance_binding_version:
# … but compatibility is proven by CONTENT HASHES (tamper-evident; two edited files can share a label)
graph_artifact_sha:            # 40-hex git blob SHA of the graph YAML (already in the base ruling spine)
ruling_schema_sha:             # digest of STEWARD-RULING-SCHEMA (post re-freeze)
governance_binding_sha:        # digest of the e3 binding-field contract
oracle_revision:               # exact revision/digest of the RCA/base-diagnosis oracle
```

The validator **rejects incompatible or unrecognized combinations** — a ruling emitted against a pre-re-freeze schema but a post-retrofit graph (or vice-versa) is invalid. **Version strings are labels, not proof:** two edited files can retain the same version, so equality of `*_version` is necessary but not sufficient — the `*_sha` digests are the tamper-evidence (SEC-NOTE C6). This prevents a half-applied *or tampered* retrofit from producing a plausible-but-wrong ruling.

## 5. Alternatives

- **Inline `e3` bindings** (proposed) vs **separate decision-binding registry** (FIB §5.1 names both as valid). Registry cleanly separates anatomy from constitutional memory but reintroduces the split-brain sync risk the arc exists to prevent (§12). Inline avoids that sync risk at exemplar scale — but it *does* mix anatomy and governance concerns on one node. **Inline is therefore an exemplar-containment choice, not the preferred permanent model:**
  > Inline `e3` metadata is admitted **for v0 locality only**. No conclusion is drawn about the long-term storage topology (inline vs registry vs other) — that is an expansion-time decision, deliberately left open.
- **Comment-form provenance (DEC-BUILD-1 redux)** — rejected by FIB §6 (formal re-freeze required; comment-form is unvalidatable).

## 6. Decisions Required

See the ADR Candidate Scope Matrix below.

### 6.1 D-3 RESOLVED (2026-08-06) — observed-only binding, State-5 route, conditional State-4 proof

The audit findings enter the graph as **ratified observations**; `authoritative_site` stays **unresolved**. The graph exposes the split-brain crack and the missing authority decision — it does **not** convert "several authority sites exist" into a decision about which should prevail (that would violate the RFC's own represent-vs-decide boundary, FIB §5).

**Ratified observation ≠ ratified authority decision.** A human may ratify *that multiple sites exist* without ratifying *which site owns the meaning*. The binding splits the two so the graph can never collapse one into the other:

```yaml
authority_site_facts:
  meaning_id: meaning-accrual-basis
  observation_status: ratified          # the SET of sites is a ratified investigation finding
  authority_status: contested           # ratified | contested | provisional — here: undecided (supersession via superseded_by)
  authoritative_site: null              # the ratified authority for this meaning; null while contested — never invented by the Steward
  authority_scope: null                 # when ratified: e.g. settlement_only | one_bounded_context | global
  ratified_by: null                     # the ratifying artifact (when authority_status=ratified)
  effective_from: null
  superseded_by: null
  observed_competing_sites:
    - close_time_materialization      # ADR-039 §D3 path
    - mint_time_recomputation         # RCA competing site
    - preview_estimate                # non-authoritative live estimate
  provenance: human_ratified_investigation   # the loyalty-accrual audit / split-brain diagnosis
```

`observation_status: ratified` + `authority_status: contested` is the exact expression of "the crack is real and recorded; the owner is undecided." A ruling that reads `observation_status: ratified` must **not** be allowed to derive an `authoritative_site` from it.

> **Terminology (this refinement, 2026-08-06).** The field is `authoritative_site` / `ratified authority`, **not** `canonical_author`. "Canonical" implies timeless, universal, context-free identity and pushes remediation into a binary (canonical vs violation); real authority is often *provisional*, *settlement-only*, *scoped to one bounded context*, or *superseded*. `authority_status` therefore carries `ratified | contested | provisional` (supersession is carried separately by `superseded_by`, so a superseded authority is not an active status), and a violation reads **"bypasses current ratified authority"** — tied to an actual decision and scope — never "non-canonical." The single-authority invariant is scoped: **at most one active ratified `authoritative_site` per `(meaning, authority_scope)`** — preserving split-brain protection without forcing one global authority across intentionally-partitioned scopes (estimate / settlement / reporting). "Canonical" is reserved for durable *semantic identity* (a meaning's stable identity), not current architectural authority.

**State-4 fixture limits (test-only — must never become production authority):**

```text
The State 4 fixture is TEST-ONLY.
It uses synthetic / explicitly fixture-scoped authority data.
It MUST NOT be serialized into the real organism graph (D3LT-ORGANISM-GRAPH-v0.yaml)
  as a real Loyalty authority binding.
Its ratified authoritative_site exists only inside the schema/golden fixture that proves the
  detection rule — never in the real e3 authority_site_facts (which stays authoritative_site: null).
```

**Actual exemplar ruling exercises State 5:** observed authority proliferation + no ratified authoritative site → `human_decision_required: true` → `next_artifact: [ADR, investigation]`, **no owner named**.

**State 4 remains a conditionally-proven rule**, demonstrated with a bounded schema/golden **fixture** using an *explicitly ratified test binding* — never asserting the real Loyalty authority is resolved:

```text
IF   authoritative_site is ratified (test fixture)
AND  a proposed change introduces another author
THEN detect competing authority
AND  prohibit direct implementation routing (route under existing authority + containment)
```

**The five-state proof therefore reads:**
- **States 1–3:** concrete Loyalty findings (ADR-039 lifecycle/posture; three invariants; per-invariant control gaps).
- **State 4:** conditional detection capability (fixture-proven, not asserted on real Loyalty authority).
- **State 5:** concrete Loyalty outcome (contested authority → human).

This is the most honest result: the crack and the missing authority decision are exposed without the Steward repairing constitutional ambiguity itself. **D-3 is therefore non-blocking** — `scope_status: unresolved_but_nonblocking`, `actual_exemplar_route: state_5`, `state_4_proof: conditional_fixture`.

---

## ADR Candidate Scope Matrix

FIB scope authority: **FIB-org-graph-governance-retrofit.md** (frozen: ratified 2026-08-06)
Exemplar boundary: theo/accrual fracture (edge `e3`), one amended ruling · Exemplar mode: **required**

| ID | Title | scope_status | containment_loop_trace | Notes |
|---|---|---|---|---|
| **D-1** | Formal ruling-schema re-freeze (add governance fields; widen `human_decision_required`; overturn DEC-BUILD-1 comment-form) | **constrained** | FIB §6 | allowed_form: *prepare* candidate schema + field semantics. forbidden_form: declaring it authoritative / self-ratifying the re-freeze (human act). |
| **D-2** | `e3` binding metadata (`governed_by`/`decision_binding`/`required_controls`/`control_evidence`/`authority_site`) | **in_exemplar** | FIB §5, §7 | Near-zero-cost guardrail on existing e3. |
| **D-3** | Does the loyalty-accrual audit finding **ratify** a theo authoritative-site? | **unresolved_but_nonblocking** (RESOLVED 2026-08-06 — see §6.1) | FIB §5.3, §9 (State 4/5), §11 | Observed-only binding: `authoritative_site: null`, sites bound as ratified observations. `actual_exemplar_route: state_5`; `state_4_proof: conditional_fixture`. No owner invented. |
| **D-4** | Which `normalized_effects` ADR-039 ratifies + provenance path | **constrained** | FIB §5.1 (PATCH-3) | allowed_form: bind `theo_materialized_at_close` via ADR-039 §D3 path. forbidden_form: inferring other effects from prose. |
| **D-5** | Three split invariants + per-invariant `required_controls`/`control_gaps` | **in_exemplar** | FIB §7, §5.2 (PATCH-5) | inv-one-theo-authority / inv-durable-close-to-accrual-obligation / inv-ledger-balance-conservation; report RCA §7 gaps; never "controlled". |
| **D-6** | Inline bindings vs separate decision-binding registry | **in_exemplar** | FIB §5.1, §12 | Design/EXEC choice; both v0-admissible. Leaning inline. |
| **D-7** | Comment-form provenance instead of formal re-freeze | **out_of_scope** | FIB §6 | Rejected; recorded for audit. |
| **D-8** | Control **execution** / effectiveness assertion | **deferred** | FIB §4, §8, §13 | §13 expansion gate. Explicit exclusion only. |
| **D-9** | `permitted_sdlc_routes` derivation (mechanical) + `required_sdlc_artifact` selection (judgment) | **in_exemplar** | FIB §5.4 (PATCH-4/7) | control-remediation is a classification, not a new artifact class. |

**Populated arrays (post-resolution):**
- `all_candidates[]`: D-1 … D-9
- `approved_candidates[]` (in_exemplar / constrained / unresolved_but_nonblocking): **D-1, D-2, D-3, D-4, D-5, D-6, D-9**
- `blocked_candidates` (terminal dispositions — resolved as explicit exclusions):
  - `out_of_scope[]`: **D-7** — rejected by FIB §6; recorded for audit, no action.
  - `deferred[]`: **D-8** — §13 expansion gate; carried as explicit exclusion, not opened.

**Gate status:** D-3 resolved (§6.1) → non-blocking. D-7/D-8 are terminal dispositions (rejected / deferred-as-exclusion), not open blockers. **No actionable blocker remains → `design-approved` may proceed.**
