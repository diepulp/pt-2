# Agentic Harness Topology — The Remediation System

**Status:** Descriptive map, not a new authority. Supersedes nothing; every claim below is sourced to the skill or artifact that actually owns it.
**Date:** 2026-08-16
**Scope:** every agent skill that participates in detecting, deciding, executing, or re-verifying a split-brain / semantic-fracture remediation in PT-2 — plus where the org-graph / Constitutional Graph Steward (the newest addition) sits inside that system.
**Not this doc:** a new routing authority, a replacement for any skill's own "How to Engage" sequence, or a static snapshot to trust over the skills themselves. This is an index. When it and a skill disagree, the skill wins — update this doc, don't argue with it.

---

## 0. Why this document exists

Split-brain remediation at PT-2 is not one skill. It is **eleven cooperating agent skills at six altitudes**, built incrementally over several months (TIA canon → Wave 2 financial model → SIGP/split-brain-authority → System Canon Propagation → the Constitutional Graph Steward / org-graph). Each was designed and documented well in isolation. None of them, until now, had a document that shows how they fit together as one system — which is exactly the gap the previous session's discovery exposed: `system-canon-propagation-authority` had silently drifted out of sync with its own source-of-truth register, and three of these skills had zero awareness the org-graph layer existed at all, despite it having already produced a binding ruling on the exact seam two of them track.

The org-graph is **the last addition** to this system (EXEC-094, 2026-08-13). Everything below it in this map predates it and was not designed with it in mind — which is precisely why it needs to be mapped explicitly rather than assumed. Read this document when: picking up the Loyalty remediation (or any other fracture) and unsure which skill owns which decision; onboarding a new skill or ADR into this system and needing to know where it plugs in; or auditing whether the system's own map (this document, or any skill's internal snapshot) still matches its source artifacts.

---

## 1. The Roster — every skill, by altitude

Six altitudes, narrowest scope at the bottom, broadest coordination at the top. "Owns" is what each skill decides; "does not" is the boundary it must route past, not absorb — every skill in this system enforces that discipline explicitly in its own "Hard Boundaries" section.

| # | Altitude | Skill | Owns | Does NOT do |
|---|---|---|---|---|
| 1 | **Intake / design-time** | `feature-pipeline` | FCTSS front-door classification (ADR-058), FIB, phase-gated new-feature design; delegates PRD authoring and EXEC generation | Implementation, fracture diagnosis of *existing* code |
| 1 | **Intake / design-time** | `prd-writer` | PRD-STD-001-conformant PRDs; Definition of Done, Exemplar Slice Discipline alignment | Architecture decisions (routes to `lead-architect`) |
| 1 | **Intake / design-time** | `lead-architect` | Bounded-context design, SRM updates, ADR creation, technical-debt evaluation | PRD authoring (delegates to `prd-writer`), EXEC generation (delegates to `build-pipeline`) |
| 2 | **Detection / diagnosis** | `split-brain-authority` | The SIGP diagnostic protocol — detects and severity-rates (S0–S5) an *existing* fracture across any domain; the 10 fracture types; the cure-pattern catalog; the standing remediation-surface priority list | Re-deciding a frozen domain end-state (routes to the mechanism owner); driving the build |
| 3 | **Mechanism end-state (domain canon)** | `tia-canon-authority` | Frozen ADR-059/060/061, SRL-TIA-001, the three-result-state model, the canonical formula and DTO — Table Inventory Accounting only | Anything outside TIA; propagation certification (routes up) |
| 3 | **Mechanism end-state (domain canon)** | `financial-model-authority` | Frozen ADR-052–057, Wave 2 ubiquitous language, the two-fact-class model, Surface Rendering Contract, outbox transport rules — Class A/B financial facts only | Loyalty valuation authority (explicitly not in scope — see §4); propagation certification |
| 4 | **Program-level propagation oversight** | `system-canon-propagation-authority` | The System Canon Propagation Register/Map/Directive; the maturity model (`proven_exemplar` → `standardized_pattern` → `propagated_standard`); the five proof-obligation classes; the expansion gate; coordinates the three lane authorities above without overriding them | Re-deciding a lane authority's frozen mechanism; driving multi-phase builds |
| 5 | **Governance binding — one exemplar seam** | `agentic-harness-authority` | Teaches and gates the org-graph / Constitutional Graph Steward arc; explains the invariant, the ruling model, the ADR-065 observed-vs-ratified firewall; routes constitutional-identity questions to a human; the FIB §16/§13 expansion-gate boundary | Producing a ruling (delegates to the worker below); diagnosing new fractures; certifying propagation |
| 5 | **Governance binding — one exemplar seam** | `constitutional-graph-steward` | The worker that runs `steward_report.py` and emits a bounded `steward_ruling` (admission or governance) against the org-graph, currently taught **one** seam: `e3` / RS→Loyalty theo/accrual | Teaching/explaining the arc (that's the skill above); mutating the graph; ratifying an `authoritative_site` |
| 6 | **Execution** | `build-pipeline` | Phased workstream execution from a frozen PRD/EXEC-SPEC/FIB; validation gates; ES-01 I1–I4 proof (atomicity/durability/idempotency/replayability) | Deciding *what* to build (consumes a frozen spec, doesn't author one) |
| — | **Cross-cutting adversarial check** | `devils-advocate` | P0–P3 structured findings against any spec, ADR, EXEC-SPEC, or migration plan at any altitude above | Producing the artifact it reviews; is invoked *by* the others, not a routing target itself |

Two skills sit just outside this roster but receive its handoffs and are worth knowing about: `qa-specialist` (post-build quality gates, route-handler coverage, E2E verification tier) and `rls-expert` (RLS policy implementation when a remediation touches casino-scoped access). Neither makes remediation *decisions* — they verify what the roster above already decided.

---

## 2. The Topology

```text
┌─────────────────────────────────────────────────────────────────────┐
│ ALTITUDE 1 — INTAKE / DESIGN-TIME                                    │
│   feature-pipeline (FCTSS/ADR-058 front door) ─┬─ prd-writer         │
│                                                 └─ lead-architect     │
│   Produces: FIB, ADR, PRD.  Prevents NEW fractures at intake.        │
└───────────────────────────┬───────────────────────────────────────────┘
                             │ a PRD/EXEC touching a mapped concern
                             │ must cite the §19 block (altitude 4)
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│ ALTITUDE 2 — DETECTION / DIAGNOSIS                                    │
│   split-brain-authority  (SIGP: detect → classify → rate S0-S5)      │
│   Produces: Semantic Clearance | Risk Register entry |               │
│             Canonicalization Directive | Block                       │
└──────────┬──────────────────────────────────────────┬─────────────────┘
           │ S3+ fracture, domain-specific              │ program-level
           ▼                                             │ "is this propagated"
┌───────────────────────────────────┐                    │ question
│ ALTITUDE 3 — MECHANISM END-STATE   │                    │
│  tia-canon-authority                │                    │
│  financial-model-authority          │                    │
│  (frozen ADRs; one formula owner;   │                    │
│   the domain's own canon)           │                    │
└──────────────┬──────────────────────┘                    │
               │ mechanism proven                          │
               ▼                                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│ ALTITUDE 4 — PROGRAM-LEVEL PROPAGATION OVERSIGHT                     │
│   system-canon-propagation-authority                                 │
│   Register + Map + Directive. Maturity model. Five proof classes.    │
│   Coordinates altitude-3 lanes; certifies workflow/consumer/         │
│   suppression — the last mile a mechanism proof never covers.        │
└───────────────────────────┬───────────────────────────────────────────┘
                             │ "has this seam's diagnosis already been
                             │  re-checked against current code, and is
                             │  its authority actually ratified?"
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│ ALTITUDE 5 — GOVERNANCE BINDING (one exemplar seam: e3 only)         │
│   agentic-harness-authority  (teacher/router)                        │
│   constitutional-graph-steward  (worker — emits the ruling)          │
│   Re-verifies a diagnosis already produced above. Does not           │
│   discover fractures. Structurally forbids "ratified observation"    │
│   from being read as "ratified authority" (ADR-065 firewall).        │
└───────────────────────────┬───────────────────────────────────────────┘
                             │ (loops back — a governance ruling's
                             │  next_artifact re-enters altitude 1)
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│ ALTITUDE 6 — EXECUTION                                                │
│   build-pipeline (workstreams, gates, I1-I4 proof, checkpoint resume)│
└─────────────────────────────────────────────────────────────────────┘

   devils-advocate (cross-cutting) attaches to any artifact produced
   at altitudes 1, 3, 4, or 6 — see the DA findings already on file for
   this arc (90-status/da-findings-post-phase-3.md) as a worked example.
```

**The one thing this diagram cannot show but must be said explicitly:** altitude 5 is not a peer of altitude 4 in scope, only in the sense that it sits above the mechanism layers. It knows **one seam**. Altitude 4 knows the whole mapped system. Do not read the stack order as "more authoritative" — read it as "narrower and newer," the opposite of what stack position usually implies.

---

## 3. The Routing Graph — how a fracture actually flows end to end

This is the sequence a real fracture follows through the roster, annotated with the org-graph's insertion point. Not every fracture reaches every stage — most stop at altitude 2 or 3 (Semantic Clearance, or a Risk Register entry with containment).

```text
1. Someone (human or agent) suspects two numbers disagree, or a PRD
   review flags a candidate fracture.
        ↓
2. split-brain-authority runs the SIGP diagnostic passes, classifies
   the fracture type(s), rates severity S0-S5.
        ↓
3. S3+  →  Canonicalization Directive, routed to the domain mechanism
   owner (tia-canon-authority / financial-model-authority) OR, if no
   domain owner exists yet, to feature-pipeline for a new ADR.
        ↓
4. Domain authority freezes the mechanism: one formula owner, one DTO,
   suppression (not deprecation) of competing surfaces. New/amended
   ADR(s) result.
        ↓
5. system-canon-propagation-authority tracks the exemplar's maturity:
   proven_exemplar → standardized_pattern → propagated_standard. It
   runs the five proof-obligation classes (mechanism, producer-
   capability, workflow certification, consumer certification,
   suppression) and the §19 PRD citation gate on every downstream PRD.
        ↓
6. prd-writer / lead-architect author the exemplar PRD citing the §19
   block; build-pipeline executes the EXEC-SPEC, proving I1-I4 under
   ES-01 discipline — this IS altitude 4's "mechanism proof" class,
   inherited, not re-run.
        ↓
7. devils-advocate adversarially reviews the spec/ADR/PRD/EXEC at
   whichever altitude produced it, before it's treated as frozen.
        ↓
8. [ORG-GRAPH INSERTION POINT] — if the seam is `e3` (RS→Loyalty
   accrual, the only seam taught so far): agentic-harness-authority /
   constitutional-graph-steward can independently re-derive, on
   demand, whether a governing ADR's REAL lifecycle status matches its
   claim, and whether the code implements or bypasses it — a check
   that re-runs every time someone asks, rather than decaying like a
   markdown diagnosis nobody re-opens.
        ↓
9. A governance ruling's `next_artifact` (so far, always an ADR because
   authority remained contested) re-enters the graph at step 1 of
   altitude 1 — closing the loop, not ending it.
```

**Where this graph currently sits for Loyalty specifically:** stuck between steps 3 and 4. `split-brain-authority` completed step 2 in full (`SPLIT-BRAIN-DIAGNOSIS-loyalty.md`, L-01..L-15) and step 3's directive was *drafted* (`LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md`) but never ratified — step 4 (an accepted ADR naming the authoritative site) has not happened. The org-graph governance ruling (step 8) independently confirmed this from source on 2026-08-13. See §4 and §6 below.

---

## 4. Where the Org-Graph Sits, and Its Boundary

Restated precisely, because it is the newest piece and the one most likely to be over- or under-trusted:

- **What it is:** a graph-shaped model of the system (organs = bounded contexts, edges = cross-context dependencies, meanings = authored facts) plus a Steward that can bind a **governance ruling** to one already-diagnosed seam — checking a governing ADR's real lifecycle status, the code's implementation posture, and whether authority is ratified or merely observed. `agentic-harness-authority` teaches and gates it; `constitutional-graph-steward` produces the ruling.
- **What it is not:** a discovery engine. The base-arc and EXEC-094 efficacy evaluations (`90-status/SKILL-GRAPH-EFFICACY-EVALUATION-v0.md`, and the fresh evaluation from this session) both independently concluded: it confirms diagnoses SIGP already produced; it has never surfaced a new fracture. Its one genuine system-wide contribution so far is topological — `observed_sibling_hazards` flags five other edges (`e7`, `e10`, `e13`, `e17`, `e18`) sharing `e3`'s gap pattern, unresolved to domain meaning, not admitted as scope.
- **Coverage today: one seam.** `e3` / `meaning-accrual-basis` (RS→Loyalty theo/accrual). Nothing else. Expanding coverage requires a new ratified directive through **FIB §13** (the live governance-arc gate) — this document does not authorize that, and neither does citing this document.
- **Why it exists alongside altitude 4, not instead of it:** `system-canon-propagation-authority` asks "is this mechanism actually propagated system-wide?" The org-graph asks "is this one already-diagnosed claim about ONE seam still true, right now, mechanically re-checkable?" Different questions. A governance ruling is not propagation certification and discharges none of the five proof-obligation classes at altitude 4.
- **The load-bearing structural move (ADR-065):** `observation_status` (is the finding ratified?) and `authority_status` (is authority decided?) are independent fields. A ratified RCA does not ratify an authority site. This is the exact distinction that let last session's reconciliation work — is `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md` actually a completed Canonicalization Directive? — resolve cleanly instead of staying an argument. See `SYSTEM-CANON-PROPAGATION-MAP.md` §11 for that correction, now made at the source.

---

## 5. Current State Snapshot (2026-08-16)

Verify against the cited artifact before trusting this table for more than orientation — it decays exactly like everything else in this system.

| Layer / artifact | Status |
|---|---|
| SRM | Canonical (v4.27.0) |
| SRL | Canonical (v1.0.0, 2026-05-29) |
| FCTSS / ADR-058 | Proposed |
| SIGP protocol | Proposed canonical |
| TIA canon (ADR-059/060/061) | Accepted 2026-05-29; implementation gate OPEN, build not started |
| Financial model (ADR-052–057) | Frozen; GAP-F1 closed (Phase 2.0); Phases 2.1–2.2 (producer propagation) in progress |
| System Canon Propagation program | 4 standardized patterns, **none** `propagated_standard`; Loyalty = `active_remediation` |
| **Loyalty Canonicalization Directive** (program artifact 2) | **Open, blocked** — corrected 2026-08-16; see `SYSTEM-CANON-PROPAGATION-MAP.md` §11 |
| Org-graph base arc (Phases 0–4) | Complete 2026-07-09; FIB §16 gate opened and consumed once (by EXEC-094) |
| Org-graph governance retrofit (EXEC-094) | Complete 2026-08-13; FIB §13 gate now the live one, unopened |
| Governance ruling on `e3` | `authority_status: contested`, `authoritative_site: null`, routes to a new human ADR |

---

## 6. How to Leverage This — picking up the Loyalty remediation next

A concrete walkthrough, since Loyalty is the live case this whole map was drawn from:

1. **Don't re-diagnose.** `split-brain-authority`'s `references/remediation-surface.md` §2.2 and the ratified `LOYALTY-DECAY-GENEALOGY-RCA.md` already have everything — L-01..L-21, M1..M5, the root cause (point-of-need authority accretion under a missing-control substrate), and the missing-control class that would have prevented it.
2. **The next concrete artifact is a human ADR**, not a new PRD or a new Steward run. It resolves what `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md` §6 already scoped as Required Decisions 1–3 (ledger/balance/liability ownership) and items 8–9 (fate of `rpc_issue_mid_session_reward`, fate of `current_balance`), strengthened by the RCA's harder evidence and the governance ruling's `control_coverage` gaps.
3. **Author it with the governance-binding facts in view** — ADR-039's real lifecycle (`approved_conditional`), the implemented/bypassed posture split, the per-invariant control gaps — rather than blind to them. Route through `lead-architect` (+ `financial-model-authority` for the valuation-authority question specifically, per the original diagnosis's own routing).
4. **Do not finalize the directive as "done" independent of the harness-integration question.** The org-graph/Steward is not yet a standing part of the harness's normal SDLC flow — it stops behind its own FIB §13 gate after one bounded exemplar. Freezing the Loyalty directive now, ahead of knowing whether/how org-graph governance becomes routine, risks freezing authority against a surface whose shape may still change. This is exactly the caveat now on record at `SYSTEM-CANON-PROPAGATION-MAP.md` §11 — treat it as load-bearing, not decorative.
5. **Once the ADR is ratified**, re-run `constitutional-graph-steward` against `e3` — the ruling should flip `authority_status` from `contested` to `ratified` with a named `authoritative_site`, closing the loop shown in §3 step 9.
6. **For any domain other than Loyalty**, this map's altitude-2/3/4 sequence (SIGP → domain canon → propagation register) is the whole story — the org-graph layer does not apply anywhere else yet, and citing it as precedent for a second seam is exactly the FIB §13 boundary this document is not authorized to cross.

---

## 7. Maintenance

This document is an index, not a source of truth — every fact in it is sourced to a skill's SKILL.md, a reference file, or a canonical artifact under `docs/issues/loyalty-split-brain/` or this folder's own `00-authority/`/`40-deliverables/`. When any of those changes in a way that alters altitude, ownership, or routing, update this document in the same change — do not let it become the ninth stale artifact this arc has had to correct. If a skill's own routing table and this document ever disagree, the skill wins; fix this document, not the skill, unless the skill itself is the thing that drifted (as happened with `system-canon-propagation-authority` on 2026-08-16 — see §5).
