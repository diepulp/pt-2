# SEC Note: Org-Graph Governance-Control-Plane Retrofit (v0 exemplar)

**Feature:** org-graph-retrofit
**Date:** 2026-08-06
**Author:** Vladimir Ivanov (design authority: agentic-harness-authority)
**Status:** Draft

> **Threat-model framing — not the standard RLS model.** This feature writes **zero database tables** and touches **no runtime service, no PII, no casino-scoped data**. The usual PT-2 security surface (casino-scoped RLS per ADR-015/020/024/030 — `rls-expert`'s domain) is **Not Applicable**: there is nothing to scope, no actor to bind, no policy to write. The real assets here are **governance-integrity** assets, and the real threats are the FIB §14 risks — authority capture, false control, governance split-brain, fixture leakage, invalid-binding acceptance, version skew. That is what this note covers.

---

## Assets (What Must Be Protected)

| Asset | Classification | Justification |
|-------|----------------|---------------|
| The represent-vs-decide firewall | Governance-integrity | If the graph ever *decides* (assigns an owner) instead of *representing*, it manufactures constitutional authority it does not have (FIB §5). |
| `authority_site_facts` fidelity (`authoritative_site: null` when contested) | Governance-integrity | A leaked/invented `authoritative_site` silently resolves an open constitutional question the RCA proves must stay open. |
| The frozen ruling-schema contract (`additionalProperties: false`) | Governance-integrity | The schema is the enforcement boundary; an un-ratified amendment becoming authoritative is a constitutional bypass (FIB §6). |
| `e3` binding evidence paths (ADR-039 §D3, provenance) | Governance-integrity | A binding that resolves to the wrong/nonexistent path is "poetic-but-unresolvable modeling" — itself a finding (FIB §12). |
| Map federation (ADRs/SRM/SDLC remain sole sources of truth) | Governance-integrity | If the graph duplicates and drifts from the ADR corpus, it becomes the very split-brain the arc exists to prevent. |
| The acceptance oracle (RCA §5/§7, base diagnosis §5) | Audit / non-repudiation | The proof *is* the reconciliation against these; corrupting the oracle corrupts the proof. |

---

## Threats (What Could Go Wrong)

| Threat | Impact | Likelihood | Priority |
|--------|--------|------------|----------|
| T1: Authority capture — Steward assigns/adjudicates an owner | High | Medium | P1 |
| T2: False control — invariant reported "controlled" because represented | High | Medium | P1 |
| T3: Governance split-brain — graph duplicates & drifts from ADR/SRM/SDLC | High | Low | P1 |
| T4: State-4 fixture leakage — test authority binding serialized into the real graph | High | Medium | P1 |
| T5: Invalid-binding acceptance — malformed/contradictory binding still yields a ruling | Med | Medium | P2 |
| T6: Version skew — ruling emitted against half-applied retrofit (schema/graph mismatch) | Med | Medium | P2 |
| T7: Self-ratification — feature freezes the schema re-freeze without the human gate | High | Low | P1 |
| T8: Unauthorized governance-artifact mutation — direct edit of graph/schema/fixtures/oracle | High | Medium | P1 |
| T9: Oracle tampering or substitution — modified/stale/mis-referenced RCA or base diagnosis | High | Medium | P1 |

### Threat Details

**T1: Authority capture** — the most important threat. The Steward converts "several sites exist" into "site X should prevail," or assigns `authoritative_site` where none is ratified. Attack vector: prose inference, code-topology discovery, or a helpful-but-forbidden "completion" of State 4. Impact: the graph manufactures constitutional authority (FIB §5.3/§11 violation).

**T2: False control (the RCA's own disease, recursed)** — a populated `required_controls` list is read as proof the invariant is enforced. Attack vector: collapsing `binding-present` into `binding-correct`. Impact: the exact missing-control blindness that caused the Loyalty decay is reintroduced inside the tool meant to detect it.

**T4: State-4 fixture leakage** — the explicitly-ratified *test* `authoritative_site` used to prove the conditional detection rule is copied into `D3LT-ORGANISM-GRAPH-v0.yaml` as if it were a real Loyalty authority binding. Impact: silently resolves the very authority question that must stay `contested` (see RFC §6.1 fixture limits).

**T8: Unauthorized governance-artifact mutation** — the note's other threats assume the graph and schema *contain* valid ratified facts; T8 is someone (human or agent) directly editing the artifacts themselves. Attack vectors: inserting a `authoritative_site` without ratification; altering `normalized_effects`; weakening `additionalProperties: false`; changing the `permitted_sdlc_routes` derivation; modifying the acceptance oracle. Impact: **the graph is an admission gate — compromising its inputs is equivalent to compromising its decisions.** This is the second failure class (corrupted artifacts), distinct from T1–T7 (misinterpreted artifacts).

**T9: Oracle tampering or substitution** — a modified, stale, or incorrectly-referenced RCA / base diagnosis makes the exemplar *appear* reconciled against the wrong authority. Attack vector: editing the oracle, or pinning a path/revision that no longer says what the proof claims. Impact: the acceptance test passes against a corrupted or wrong oracle — the proof is hollow.

---

## Controls (How We Mitigate)

| Threat | Control | Implementation |
|--------|---------|----------------|
| T1 | Backend-derived `human_decision_required` + represent-vs-decide firewall | RFC §4.1; mechanical derivation on genuine constitutional need; `authoritative_site` never Steward-authored (FIB §5.3). |
| T1 | **Validated** provenance-gating (not merely present) | See C2 — presence alone is insufficient; path must resolve, artifact must be an allowed authority type, cited section must support the claim, human ratification must be recorded. |
| T2 | §4 governance surface: binding-present ≠ binding-correct | Control coverage reports `bound_evidence` / `control_gaps` only; effectiveness is cited & routed, never concluded. |
| T3 | Map-federation | Bind by stable path/ID/status/effect; no corpus ingestion (FIB §12); graph stores no second copy of ADR/SRM/SDLC prose. |
| T4 | Fixture limits (test-only, fixture-scoped) | RFC §6.1: State-4 ratified author lives only in schema/golden fixtures; real `e3` stays `authoritative_site: null`. |
| T5 | Fail-closed validation | RFC §4.3: unresolvable path / invalid lifecycle-posture / route-outside-permitted-set / missing provenance → validation failure, **no** admissibility emitted. |
| T6 | **Content-hash** compatibility (not just version strings) | See C6 — `graph_artifact_sha` + `ruling_schema_sha` + `governance_binding_sha` + `oracle_revision`; two edited files can share a version string, so equality of labels is insufficient. |
| T7 | Prepare-≠-ratify firewall | Boundary + RFC §3.2: feature prepares a *candidate* schema; the re-freeze is a human act (FIB §6). |
| T8 | Change-control on constitutional files | See C8 — protected branch/review gate, CODEOWNERS/designated human approval, diff review for constitutional files, no autonomous merge, provenance in commit/amendment metadata. |
| T9 | Oracle integrity + revision pinning | See C9 — exact path + revision/hash pinned; content digest recorded; human confirms oracle version; changed/unresolved oracle → validation failure. |

### Control Details

**C1: Backend-derived `human_decision_required`**
- **Type:** Preventive
- **Location:** `steward_report.py` mechanical tier (not skill judgment)
- **Enforcement:** Emission code — the §11 escalation cannot be skipped by a reasoning agent.
- **Tested by:** `test_steward_report.py` + golden fixture for the State-5 exemplar (contested → human, no owner named).

**C2: Validated provenance (not merely present)**
- **Type:** Preventive / Detective
- **Mechanically verifiable (graph/validator):** provenance field *present* + cited path *resolves* + artifact is an *allowed authority type* (ADR / ratified investigation / accepted review).
- **Human-established (review):** cited section actually *supports* the normalized claim + required human ratification is *recorded*. Semantic correctness cannot be mechanically proven — the graph verifies the first three; human review establishes the last two.
- **Failure mode:** any of the first three failing → validation failure (C5). The last two unmet → `human_decision_required`.

**C5: Fail-closed validation**
- **Type:** Preventive / Detective
- **Location / ownership:** the enforcing component is a **required implementation decision** for the exemplar PRD/EXEC. The feature boundary names `steward_report.py` (emission), schema validation, and test files (`test_steward_report.py`, `run_golden.py`, negative-test fixtures). A prior draft named `validate_graph.py`; **which component owns the new governance validations (fail-closed, provenance resolution, hash/version checks, oracle pinning) must be named explicitly in the PRD** — security controls must not rest on a validator of ambiguous ownership or existence.
- **Enforcement:** A malformed binding halts the ruling; it does not degrade to a gap or a guess.
- **Tested by:** negative-test fixtures (invalid path, invalid posture combo, out-of-set route, missing provenance).

**C6: Content-hash compatibility**
- **Type:** Preventive
- **Rationale:** matching version *strings* do not prove compatibility — two edited files can retain the same label. Hashes provide tamper-evidence and reproducibility.
- **Binding:** every ruling records `graph_artifact_sha`, `ruling_schema_sha`, `governance_binding_sha`, `oracle_revision`. The validator rejects incompatible/unrecognized combinations. `graph_artifact_sha` already exists in the base ruling spine (40-hex git blob SHA); this extends the pattern to the schema, binding contract, and oracle.

**C8: Change-control on constitutional files**
- **Type:** Preventive
- **Location:** repository governance (branch protection / review gates), not the runtime.
- **Controls:** protected branch or equivalent review gate on `40-deliverables/*` and the schema/graph; CODEOWNERS or designated human approval for constitutional files; mandatory diff review; **prohibition on autonomous merge**; provenance recorded in commit or amendment metadata.
- **Status:** some of these are **repository-infra obligations** that may not yet be in place — tracked as implementation obligations for the PRD/EXEC, not assumed present.
- **⚠ AMENDED 2026-08-12 — see [Disposition Amendment 1](#disposition-amendment-1-human-2026-08-12--c8-deferred-for-single-maintainer-exemplar).** The *independent repository enforcement* limb of C8 (branch protection, CODEOWNERS) is **deferred** for the v0 exemplar under a single-maintainer operating model, with residual risk explicitly accepted and compensating controls named. The *diff-review*, *no-autonomous-merge*, and *provenance* limbs remain in force as operator discipline. C8 is **not** satisfied and is **not** pretended to be satisfied — it is deferred on the record.

**C9: Oracle integrity + revision pinning**
- **Type:** Preventive / Detective
- **Controls:** the RCA §5/§7 and base diagnosis §5 are referenced by **exact path + revision/content digest**, not a bare path; human review confirms the referenced oracle version is the intended one; an unresolved or *changed* oracle digest → validation failure (the proof cannot silently reconcile against a moved target).

---

## Deferred Risks (Explicitly Accepted for v0)

| Risk | Reason for Deferral | Trigger to Address |
|------|---------------------|-------------------|
| No control **execution** (can't prove a bound control actually works) | v0 reports binding-presence only; execution is §13 | A ratified §13 directive after exemplar efficacy review |
| No CI enforcement of control coverage / rulings | §13 expansion gate | Same |
| No runtime/code-topology drift detection of authority sites | Code-discovery is §13; sites enter as ratified findings only | Same |
| Real `authoritative_site` for theo/accrual unresolved | Constitutional decision reserved to a human (D-3 / §11) | A future human ADR ratifying the authority-site |
| **Independent repository enforcement of C8** (branch protection / CODEOWNERS) | **Amendment 1 (2026-08-12):** under a single-maintainer model, CODEOWNERS routes review to the same human who authored the change — ceremonial separation, not real separation. Compensating controls (C2/C6/C9 + human ratification gates) carry the integrity load. | Any `mandatory_revisit_trigger` in Amendment 1 fires — second human contributor, autonomous merge/write capability, Steward materially gating production work, or governance layer expanding beyond the exemplar |

---

## Data Storage Justification

**No runtime or database storage — but the artifacts ARE the security assets.** The feature persists no fields to any database and stores no PII, secrets, or financial values. It *does* persist governance artifacts (the graph YAML, the schema, fixtures, and the ruling) in **version control**, which therefore require **integrity, provenance, review, and change-control** protections (T8/T9, C8/C9). Repository artifacts being the security surface is the whole point: the graph is an admission gate, so its stored inputs must be tamper-evident and change-controlled, not merely present.

---

## RLS Summary

**N/A — no tables.** This feature creates and touches zero database tables; there is no CRUD surface and therefore no RLS policy. Casino-scoped tenancy (ADR-015/020/024/030) does not apply. Recorded explicitly so the absence is a *decision*, not an omission.

---

## Validation Gate: sec-approved

**Posture:** `security_posture: conditionally_sound`. The note now covers **both** failure classes — *Steward misinterprets governance* (T1–T7) **and** *governance artifacts themselves are corrupted* (T8, T9). Several controls are **implementation obligations**, not yet-present controls; they must be realized in the exemplar PRD/EXEC before they can be checked as enforced.

- [x] Both failure classes modeled (misinterpretation T1–T7; artifact corruption T8/T9)
- [x] Storage reframed — artifacts in version control ARE the assets (not "no storage")
- [x] Each threat has a control or explicit deferral
- [x] Dominant threats (T1 authority capture, T8 artifact mutation) have *preventive* controls, not documentary ones
- [ ] **Implementation obligations to realize in PRD/EXEC (blocking full enforcement):**
  - [~] Repository artifact-mutation change-control (C8) — **DEFERRED per Amendment 1 (2026-08-12)** for the single-maintainer exemplar. Independent enforcement (branch protection / CODEOWNERS) is *not* configured and is *not* claimed to be; diff-review / no-autonomous-merge / provenance limbs remain in force as operator discipline. Not a `fail_closed` for the v0 exemplar; reverts to blocking on any Amendment 1 revisit trigger.
  - [ ] Oracle integrity + revision pinning (C9 — path+digest, not bare path)
  - [ ] Content-hash compatibility (C6 — `graph_artifact_sha`/`ruling_schema_sha`/`governance_binding_sha`/`oracle_revision`), reconciled into RFC §4.4
  - [ ] Validator ownership named (C5 — which component enforces the new governance validations)
  - [ ] Provenance *validation* (C2 — resolve + allowed-type + section-supports + ratification-recorded), not mere presence

### Disposition (human, 2026-08-06) — accepted with mandatory triggers

**Gate meaning:** *Security **design** is approved; **implementation** is not releasable until all named controls are enforced and verified.* This preserves phase separation (design specifies, build realizes) without treating unimplemented controls as already effective.

```yaml
sec_approved: true
approval_mode: accepted_with_mandatory_triggers
mandatory_triggers:
  before_first_real_constitutional_artifact_accepted:   # ← stronger than "before first ruling"
    - C8 repository change-control enforced
      # the graph/schema/oracle must not be mutated during the build under weaker controls;
      # C8 must be live before ANY real constitutional artifact (binding, schema re-freeze,
      # authority-site fact) is accepted — not merely before production release.
  before_exemplar_can_ship:
    - C2 provenance validation implemented (resolve + allowed-type + section-supports + ratification-recorded)
    - C5 validator ownership named and implemented
    - C6 content-hash compatibility enforced (graph_artifact_sha/ruling_schema_sha/governance_binding_sha/oracle_revision)
    - C9 oracle revision pinning enforced
release_rule:
  unmet_trigger: fail_closed
fixture_nuance:
  # The State-4 synthetic fixture MAY be developed earlier, but it stays fixture-scoped
  # and CANNOT satisfy the "first real ruling" gate (it is not a real constitutional artifact).
  state_4_fixture: may_precede_but_never_counts_as_real_ruling
```

These become **mandatory PRD/EXEC obligations**. The build cannot ship the exemplar ruling until all are enforced and verified; any unmet trigger is `fail_closed`.

---

### Disposition Amendment 1 (human, 2026-08-12) — C8 deferred for single-maintainer exemplar

**Authority:** human (Vladimir Ivanov, sole maintainer). This is the *upstream SEC disposition change* that EXEC-094 `DEC-094-8` names as the only lawful route to a C8 disposition other than `fail_closed`. It is **not** a build-local waiver, and EXEC-094 has not been granted one — the disposition itself has moved.

**What changed and what did not.** C8's `before_first_real_constitutional_artifact_accepted` trigger previously required *independent repository enforcement* to be live before WS1 committed the first real binding. That limb is now **deferred**. The control is **not** reclassified as satisfied, and no CODEOWNERS entry or branch-protection rule is to be created to manufacture the appearance of one.

**Why deferral beats configuration here.** Under a single-maintainer operating model, CODEOWNERS routes review of a change to the same human who authored it, and branch protection gates a merge that same human approves. That is ceremonial separation, not separation of duty — it produces an audit trail that *reads* as independent review while providing none. Configuring it would make the control harder to reason about later, because a future reviewer would see an enforced C8 and reasonably infer a second pair of eyes existed. An explicit deferral is the more honest posture and the more useful record.

```yaml
c8_posture: deferred_for_single_maintainer_exemplar
scope: PRD-094 / EXEC-094 v0 exemplar only
supersedes: mandatory_triggers.before_first_real_constitutional_artifact_accepted (C8 limb only)
unchanged: before_exemplar_can_ship (C2/C5/C6/C9 remain fail_closed, fully in force)

accepted_residual_risk:
  - no independent repository enforcement of constitutional-file mutation
  - governance artifacts rely on sole-maintainer review discipline
  - direct main mutation remains technically possible

temporary_controls:
  # (a) already-engineered — realized in code by this build, not merely promised
  - human ratification remains mandatory          # WS3 re-freeze gate, WS8 efficacy gate
  - record exact artifact hashes                  # C6 / DEC-094-3 five digests, emitted by WS4
  - keep provenance and final ruling validation   # C2/C5/C9 + WS7 post-judgment re-validation
  # (b) operator discipline — not enforced by tooling, held by the maintainer
  - inspect governance diff before commit
  - do not grant additional write access casually

mandatory_revisit_trigger:
  - a second human contributor gains write access
  - any autonomous merge or autonomous write capability is introduced
  - the Steward begins gating production work materially
  - the governance layer expands beyond the v0 exemplar (FIB §13/§16)

on_revisit: >
  C8 reverts to its original fail_closed posture and independent enforcement must be
  configured before further constitutional artifacts are accepted. At that point
  CODEOWNERS becomes substantively valuable rather than ceremonial.
```

**Residual-risk argument.** Three of the five temporary controls above are not promises — they are controls this build actually implements (C6 content hashes, C2/C5/C9 provenance validation, and two hard human ratification gates). The integrity properties C8 was protecting — *tamper-evidence* and *no silent mutation of the graph, schema, or oracle* — are therefore still carried, by content digests and fail-closed validation rather than by branch permissions. What is genuinely lost is **independent review** and **enforcement against a maintainer acting against their own discipline**, both of which are single-maintainer-inherent and are accepted above by name.

**T8 disposition under this amendment.** T8 (constitutional-artifact mutation) drops from *preventively controlled* to **detectively controlled** — a mutation is no longer prevented, but remains evident via C6 digests and C9 oracle pinning. The threat table's T8 row should be read through this amendment.

**WS0 obligation under this amendment.** WS0 does **not** become a no-op for C8. It must still record the branch-protection and CODEOWNERS state **as found** (currently: not protected; zero constitutional-path coverage; placeholder owner `@pt2-frontend-team`), cite this amendment as the disposition under which that state is acceptable, and ship the re-runnable check script so the revisit triggers are mechanically detectable later. Recording the state as found is what keeps this a deferral rather than a pretense.
