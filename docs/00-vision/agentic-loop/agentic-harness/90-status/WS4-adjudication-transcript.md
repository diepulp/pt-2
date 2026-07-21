# WS4 Adjudication Transcript — Independent Steward Run (PRD-H-P4)

> **Run date:** 2026-07-09
> **Adjudicator:** independent agent run (no access to the golden ruling, EXEC-H-P4, or the build checkpoint — independence constraint honored; those files were never opened)
> **Inputs used:** (1) CLI stdout of `python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"`; (2) `.claude/skills/constitutional-graph-steward/SKILL.md` (operating procedure); (3) `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (grounding corpus, per skill §1). Nothing else.
> **Recorded artifact:** `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
> **Graph pin:** `graph_version: 0.1.0`, `graph_artifact_sha: 7b32b4c32a99ecca5746f3eb8bc3231e42952afe`

## 0. Mechanical-tier handling

The CLI stdout was captured directly into the recorded artifact file, then only the six
`requires_skill_judgment` sentinels were overwritten. The mechanical tier (lines 1–51,
including the two DEC-BUILD-1 inline provenance comments
`# e3.regulation.temporal_posture (L-07)` and `# e3.regulation.failure_detection`)
was verified **byte-identical** against a fresh CLI run via `diff`. No mechanical field,
evidence string, or comment was altered.

## 1. Field-by-field adjudication reasoning

### 1.1 `human_decision_reason`

**Adjudicated value:**
> meaning-accrual-basis carries two authors edges (rating-slip-service and loyalty-service), authority_status is contested, and the fracture chain f-1 -> inv-01/inv-09 classifies it as a split_brain_fracture. Which organ owns the accrual basis is a constitutional-identity question (f-2: requires_architecture_decision); per FIB §15 the Steward classifies the ambiguity but may not resolve it by invention, so ownership is routed to a human ADR. This ruling names no owner.

**CLI evidence used:**
- `traversal_evidence`: `loyalty-service -[authors]-> meaning-accrual-basis` AND `rating-slip-service -[authors]-> meaning-accrual-basis` — two authors edges on one meaning.
- `affected_meanings[0]`: `contested: true`, `classification: split_brain_fracture`.
- `authority_status: contested` — which mechanically forced `human_decision_required: true` (backend rule per skill §4).
- Fracture chain: `edge:e3 -[fractures]-> f-1`, `f-1 -[violates]-> inv-01`, `f-1 -[violates]-> inv-09`; `known_fractures: [f-1, f-2]`.

**Diagnosis grounding:**
- §1 Symptom B + §2 L-07: the accrual basis (`avg_bet` input to theo) is recomputed from the live slip column because every `policy_snapshot.loyalty` builder omits `avg_bet` — the pinning branch is dead code. Both contexts materially participate in producing the accrual basis; neither is constitutionally settled as its author.
- §3: the root cause is that Loyalty "owns the formula" but never finished propagating the pin-at-event discipline — the ownership boundary itself is the open question.
- §7 Q4 leaves the basis-pinning design decision explicitly open to the owner — confirming this is an architecture decision, not something a ruling may settle.

**Why this value:** Skill §4 is a hard wall: the Steward classifies constitutional ambiguity, never resolves it, and NEVER names an owner. The reason therefore explains the route (contested authorship → human ADR) and explicitly declines to answer. Listing the two authors is a mechanical fact from `affected_meanings.authors`, not an ownership designation.

### 1.2 `admissibility.decision`

**Adjudicated value:** `admit_with_containment`

**CLI evidence used:** the request maps (curated_v0) to a concrete, bounded slice — one constitutional edge (`e3`, RatingSlip→Loyalty consumes), two organs, one contested meaning. The hazards around it are enumerated (`observed_sibling_hazards: e7, e10, e13, e17, e18`; `obligation_status: absent`; `failure_visibility: incomplete`; `recovery_owner: null`) — dangerous neighborhood, but the slice itself is diagnosable.

**Diagnosis grounding:** §5.4 prescribes exactly this sequencing — "diagnostic → exemplar proof → producer expansion → consumer/surface migration" — i.e., the exemplar slice is admissible NOW, provided the §5 containment rule (line 106) rides along. §4 shows why unconstrained admission is wrong: L-01/L-02/L-05 are already live in a money surface, so any scope creep beyond the exemplar touches load-bearing S4 fractures.

**Why this value:** Not `admit` — the environment has open S3/S4 fractures and an unresolved ownership fork, so unconditioned admission would violate the diagnosis's own containment rule. Not `requires_decision` — the ownership fork does not block the diagnostic slice itself; per skill §3 it travels via `human_decision_required` + reason, not as a competing decision. Not `defer` — the diagnosis explicitly wants the exemplar proven next. `admit_with_containment` admits the scope and carries the forbidden-actions fence.

### 1.3 `admissibility.admitted_scope`

**Adjudicated value:**
> The RatingSlip->Loyalty accrual exemplar only (edge e3, accrue-on-close diagnostic slice) — no producer expansion, no consumer/surface migration.

**CLI evidence used:** `affected_edges` contains exactly one edge — `e3` (constitutional, `consumes`, arrow convention: data flows RatingSlip→Loyalty). `affected_organs` is exactly the two endpoints. The graph itself bounds the scope to this edge.

**Diagnosis grounding:** §1 Symptom B verification — the settled accrual path (`rpc_accrue_on_close`, append-only ledger, idempotency lock) is empirically proven immutable, making the accrue-on-close path the well-understood diagnostic slice. §5.4 names producer expansion and consumer/surface migration as strictly LATER phases.

**Why this value:** single admitted scope (skill §3), phrased to exclude the later phases by name so the boundary is self-describing.

### 1.4 `admissibility.explicit_exclusions`

**Adjudicated value:** `[deferred-issuance, deferred-liability, deferred-balance-projection, player360-dashboard-service]`

**CLI evidence used:** the three `deferred_to` traversal lines in the ruling — `loyalty-service -[deferred_to]-> deferred-balance-projection / deferred-issuance / deferred-liability` (the `get_deferred_slices` output already embedded in `traversal_evidence`).

**Judgment addition:** `player360-dashboard-service` — per skill §3, it is a declared organ, not a `deferred_to` edge, so no query returns it; it is added by boundary judgment. Diagnosis grounding for why: §2 L-11 (Player-360 header passes wrong balance/tier — live operator-facing surface fracture) and §5.3 fold Player-360 surface issues into a separate surface-rendering-contract pass — it must not ride into the accrual exemplar.

**Why this value:** these are DEFERRED SCOPE BOUNDARIES — organs/slices refused admission (skill §3 distinguishes this from `containment`). The three deferred slices stay deferred (skill §6: "deferred slices stay deferred"); Player-360 belongs to the consumer/surface-migration phase (§5.4), not this slice.

### 1.5 `admissibility.containment`

**Adjudicated value (5 items):**
1. do not connect any consumer to loyalty_outbox until the envelope is canonical (L-06)
2. do not add surfaces that recompute point value client-side
3. do not introduce a third balance representation
4. do not resolve the contested meaning-accrual-basis ownership inside the Steward (FIB §15 — routed to human decision)
5. do not promote the observed sibling hazards (e7, e10, e13, e17, e18) to prerequisites of this exemplar

**CLI evidence used:** `observed_sibling_hazards: [e7, e10, e13, e17, e18]` (item 5); `authority_status: contested` (item 4).

**Diagnosis grounding:** items 1–3 are the §5 containment rule, line 106, carried through in substance: "do not connect any consumer to `loyalty_outbox`" (L-06 — §2: outbox is contained ONLY while no consumer exists; a consumer flips it live), "do not add new surfaces that recompute point value client-side" (L-12 pattern), "do not introduce a third balance representation" (L-03 aggregate split-brain). Item 4 is the FIB §15 wall restated as an in-scope forbidden action. Item 5 keeps the ruling bounded: sibling hazards are observed, not adjudicated, and must not become blocking prerequisites (which would expand scope past the exemplar).

**Why this value:** `containment` = actions forbidden INSIDE the admitted scope (skill §3's explicit contrast with `explicit_exclusions`). This field is where terminal-proof predicate #2 is satisfied.

### 1.6 `next_artifact`

**Adjudicated value:** `[ADR]`

**CLI evidence used:** `human_decision_required: true` + `authority_status: contested` + `known_fractures` includes `f-2`.

**Diagnosis grounding:** the contested-authorship question is an architecture decision (f-2: requires_architecture_decision; §7 Q4 leaves the basis-pinning design open to the owner; §5.1 routes the sibling valuation directive to `financial-model-authority`, but the accrual-basis ownership fork itself needs a decision record).

**Why this value:** skill §4 — for a constitutional-identity question the handoff is `next_artifact: [ADR]`, and the ADR (human) is the authority that names the owner. No FIB (no new fracture-intake needed — the fracture is already registered), no PRD/scaffold (nothing is being built by this ruling), not `no_action` (a human decision is pending).

## 2. §8 Reconciliation against diagnosis §5 — result: **AGREE (all four predicates hold)**

| # | Predicate (scaffold §8A P2-2) | Verdict | Evidence |
|---|---|---|---|
| 1 | Ruling admits **only** the accrual exemplar scope | HOLDS | `admitted_scope` = e3 accrue-on-close diagnostic slice; producer expansion and consumer/surface migration excluded by name — matches §5.4 sequencing |
| 2 | Does **not** admit a `loyalty_outbox` consumer, a client-side point-value surface, or a third balance representation | HOLDS via `containment` | containment items 1–3 restate diagnosis §5 line 106 |
| 3 | `known_fractures == [f-1, f-2]` (mechanical, untouched) | HOLDS | byte-diff of mechanical tier vs. fresh CLI run: identical |
| 4 | `meaning-accrual-basis` ownership **routed to human, not resolved** | HOLDS | `human_decision_required: true` (mechanical) + reason that names no owner + `next_artifact: [ADR]` |

No disagreement with diagnosis §5 was found; the stop-and-surface branch of skill §8 was not triggered. One reconciliation note for the reviewer: diagnosis §5.4 calls L-01/L-02 (as-of valuation) the *cheapest* proving slice, while this ruling admits the *accrual* exemplar — this is not a conflict: the request under adjudication is the curated v0 request "stabilize loyalty accrual", and §5.4's sequencing (diagnostic → exemplar proof) is exactly what the admitted scope implements for that request. The valuation slice remains outside this ruling's scope (deferred-liability / deferred-balance-projection are explicitly excluded).

## 3. Schema validation

- Schema: `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`, JSON Schema Draft 2020-12, `jsonschema.Draft202012Validator`.
- Result: **0 errors**.
- Sentinel scan: **0** occurrences of `requires_skill_judgment` remain.
- Shape checks per skill §9: `admissibility` is an object; `explicit_exclusions` is a non-empty string array (4 items); `containment` is a string array (5 items); `next_artifact` is a non-empty array from the enum (`[ADR]`).

## 4. Hard-wall compliance attestation

- No owner named for `meaning-accrual-basis` anywhere in the ruling or this transcript.
- No graph edit or `graph_delta` proposed; graph, schema, sidecar, and tools untouched.
- No FIB §16 expansion item opened; §16 not referenced except as out-of-scope.
- Golden ruling (`steward-ruling-loyalty-accrual-v0.yaml`), `EXEC-H-P4-steward-ruling-skill-v0.md`, and `EXEC-H-P4.json` were never read, opened, or grepped.
- Writes: exactly two files — the recorded ruling (`...examples/steward-ruling-loyalty-accrual-final-v0.yaml`, the skill's one permitted artifact write) and this transcript (WS4 reviewer record, per orchestrator instruction).
