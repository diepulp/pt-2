Phase 1 complete. WS1 gate is automated and GREEN; WS2's gate is artifact-review, which needs you.

  ★ Insight ─────────────────────────────────────
  DEC-094-1's premise turned out to be verifiable, not just asserted. I probed the amended schema with a stray sibling key on e3 — rejected, "Additional properties are not allowed ('governed_by' was unexpected)".
  That's the concrete reason the graph schema needed amending at all and not just the ruling schema. The decision claimed it; the probe proves it.

  More usefully, two probes came back ACCEPTED — and they're the honest boundary of this gate. A lifecycle rounded up to accepted, and a non-null authoritative_site, both pass structural validation. Neither is
  catchable at Phase 1: the first needs C2's section-supports predicate (does ADR-039 actually say that?), the second needs the AC-3 real-graph authority pin. Both are WS5. This is precisely what DEC-094-10
  rescoped the WS1 gate claim to say — and now it's empirically confirmed rather than assumed. The Phase-1 gate proves structural admissibility, full stop.

  DA VER-9's fix is holding under test. steward_report.py still exits 0 after WS2, because the candidate went to candidate/ and the canonical path is byte-untouched. Had the candidate landed on the canonical
  path, the emission code would have been broken from WS2 straight through WS4 — three phases — and WS3 would have been ratifying a contract downstream work had already run against.
  ─────────────────────────────────────────────────

  WS1 — graph schema + e3 binding

  ┌──────────────────────────┬──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
  │          Check           │                                                                                      Result                                                                                      │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ validate_graph.py        │ GREEN — 17 organs / 22 edges / 8 fractures, unchanged                                                                                                                            │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Full graph vs amended    │ GREEN                                                                                                                                                                            │
  │ schema                   │                                                                                                                                                                                  │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ lifecycle                │ approved_conditional — normalized from ADR-039's own "Approved (conditional — see Approval Conditions)", with Approval Condition 3 barring advancement to Accepted.              │
  │                          │ lifecycle_source.verbatim_status carries the source string so a reviewer can check the normalization without opening the ADR                                                     │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Posture evidence         │ Two elements, distinct paths — 114918:114-124 (materializes) vs 131945:270-276 (mint recomputes). Both read on disk, both cited_by the RCA appendix rather than code-discovered  │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Invariants               │ All three bound, gaps sourced from RCA §7 by anchor                                                                                                                              │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ authoritative_site       │ null; authority_status: contested                                                                                                                                                │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ controlled/satisfied     │ absent from the entire vocabulary — control_gaps carries minItems: 1, so a zero-gap "controlled" claim is structurally inadmissible                                              │
  │ token                    │                                                                                                                                                                                  │
  └──────────────────────────┴──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

  WS2 — candidate re-freeze

  Valid Draft-2020-12 schema, 31 required fields including all six ADR-064 governance fields and all five DEC-094-3 digests (40-hex git blobs, 64-hex SHA-256 for the binding — distinct patterns so they can't be
  confused). The ruling-side lifecycle enum independently admits approved_conditional; WS2's spec specifically warned the two schemas don't sync automatically, and it was right to.

  human_decision_required is narrowed to ADR-064 item 3's three triggers. I added a mechanical human_decision_trigger array recording which fired — otherwise the narrowing is a boolean a reviewer has to take on
  faith.

  The archive is byte-identical to the pre-re-freeze canonical (git hash-object → 9f6646b3…), which gives AC-10 a verifiable target rather than a re-typed approximation.

  Regression after all of Phase 1: validate_graph GREEN · test_steward_report 6/6 · test_validate_regression GREEN · run_golden 11/11.

  Your artifact-review gate on WS2 — the spec asks you to confirm the candidate carries all six governance fields, the five digests, the narrowed trigger, and is marked NOT authoritative. It is; the file opens
  with a CANDIDATE — NOT AUTHORITATIVE. NOT RATIFIED. banner explaining that WS3 promotes it by copying exact bytes.

  Two things worth your attention before you pass it:

  1. I did not encode AC-4's single-member next_artifact in the schema, deliberately — that rule belongs to validate_governance.py as the C5 named owner. Encoding it in both places would create two enforcement
  sites for one invariant, reproducing inv-one-theo-authority's own failure mode inside the harness. If you'd rather have belt-and-braces, say so and I'll add it, but I think one owner is the right call here.
  2. I added investigation to the route enums. ADR-065 names it in the permitted set and DEC-094-7 (corrected) says the worker may lawfully select it. The pre-re-freeze enum lacked it, so without this WS7 could
  not select investigation even though the spec says doing so is a valid pass.


⛔ WS3 — HUMAN RE-FREEZE GATE (Phase 2)

  PRD-094 · constitutional act · prepare != ratify · no agent may self-authorize

  What you are ratifying

  Promotion of candidate/STEWARD-RULING-SCHEMA-v0.candidate.yaml → canonical STEWARD-RULING-SCHEMA-v0.yaml.

  Diff: +323 / −8 lines. required grows from 20 → 31 fields. Nothing is deleted; two things are modified (human_decision_required description narrowed, next_artifact enum gains investigation).

  ┌────────────────────────────────┬────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
  │     ADR-064 Decision item      │                                                                           Realized in candidate                                                                            │
  ├────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ 1 — governance tier as formal  │ governing_decisions, control_coverage, authority_site_facts, permitted_sdlc_routes (mechanical) + required_sdlc_artifact, selected_route_reason (judgment). Terminology    │
  │ fields                         │ per ADR-064: authoritative_site / authority_status: ratified|contested|provisional / superseded_by separate — no canonical_author                                          │
  ├────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ 2 — overturn DEC-BUILD-1       │ Governance provenance is now validated fields, not comments. Scoped to this tier only                                                                                      │
  │ comment-form                   │                                                                                                                                                                            │
  ├────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ 3 — narrow                     │ Narrowed to the three triggers, plus a new mechanical human_decision_trigger enum array so the narrowing is auditable rather than asserted                                 │
  │ human_decision_required        │                                                                                                                                                                            │
  ├────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ 4 — content-hash               │ 5 digests: ruling_schema_sha, governance_binding_sha, oracle_rca_revision, oracle_base_revision + pre-existing graph_artifact_sha. Byte sources pinned per DEC-094-3       │
  │ tamper-evidence                │                                                                                                                                                                            │
  └────────────────────────────────┴────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

  Preconditions — all verified just now

  Candidate is valid Draft-2020-12 ................. PASS (31 required)
  Canonical path untouched (blob 9f6646b3) ......... PASS  ← DA VER-9 holds structurally
  Archive == pre-re-freeze bytes ................... PASS (identical to git blob)
  No downstream WS ran against candidate ........... PASS (validate_governance.py, fixtures/,
                                                      test_governance_binding.py absent)
  validate_graph.py ................................ GREEN 17 organs / 22 edges / 8 fractures
  test_steward_report.py ........................... GREEN 6/6
  test_validate_regression.py ...................... GREEN
  run_golden.py .................................... GREEN 11/11

  Two findings you should have before deciding

  FIND-094-B — AC-10's protection is planned, not built. The checkpoint states the two example rulings "are re-pointed at archive/…prerefreeze.yaml." They are not. The archive file exists, but no consumer
  references it — test_steward_report.py:61 still resolves RULING_SCHEMA_PATH to the canonical path and validates both examples (:62, :63) against it at :120.

  So the blast radius of approving is larger than the checkpoint's "expected breakage" note says:

  ┌────────────────────────────────────────────┬───────────────────────────────────┬────────────────────────────────────┐
  │              After promotion               │              Effect               │             Who fixes              │
  ├────────────────────────────────────────────┼───────────────────────────────────┼────────────────────────────────────┤
  │ steward_report.py:68 self-validation       │ fails                             │ WS4 (expected, documented)         │
  ├────────────────────────────────────────────┼───────────────────────────────────┼────────────────────────────────────┤
  │ test_steward_report.py — CLI output check  │ fails                             │ WS4                                │
  ├────────────────────────────────────────────┼───────────────────────────────────┼────────────────────────────────────┤
  │ test_steward_report.py — 2 example rulings │ fails                             │ unowned — needs the AC-10 re-point │
  ├────────────────────────────────────────────┼───────────────────────────────────┼────────────────────────────────────┤
  │ run_golden.py                              │ unaffected (no schema validation) │ —                                  │
  └────────────────────────────────────────────┴───────────────────────────────────┴────────────────────────────────────┘

  Not a reason to refuse; it's a reason to hand WS4 the re-point explicitly instead of discovering it as a red test. Do not cure it by making governance fields optional — that silently defeats the re-freeze
  (DEC-094-5).

  FIND-094-C — byte-for-byte copy carries a self-negating header. Candidate lines 1–41 are the banner CANDIDATE — NOT AUTHORITATIVE. NOT RATIFIED. DO NOT LOAD AS THE CONTRACT. A literal byte copy installs that
  text at the top of the ratified constitutional contract. The two rules collide: "no re-authoring" (anti-drift) vs. a canonical file declaring itself non-canonical. The narrow resolution is to strip only the
  41-line banner and leave every schema byte untouched — recorded in the ratification record as a mechanical de-bannering, with the diff proving no semantic byte moved.

  Phase 1 complete. WS1 gate is automated and GREEN; WS2's gate is artifact-review, which needs you.

  ★ Insight ─────────────────────────────────────
  DEC-094-1's premise turned out to be verifiable, not just asserted. I probed the amended schema with a stray sibling key on e3 — rejected, "Additional properties are not allowed ('governed_by' was unexpected)".
  That's the concrete reason the graph schema needed amending at all and not just the ruling schema. The decision claimed it; the probe proves it.

  More usefully, two probes came back ACCEPTED — and they're the honest boundary of this gate. A lifecycle rounded up to accepted, and a non-null authoritative_site, both pass structural validation. Neither is
  catchable at Phase 1: the first needs C2's section-supports predicate (does ADR-039 actually say that?), the second needs the AC-3 real-graph authority pin. Both are WS5. This is precisely what DEC-094-10
  rescoped the WS1 gate claim to say — and now it's empirically confirmed rather than assumed. The Phase-1 gate proves structural admissibility, full stop.

  DA VER-9's fix is holding under test. steward_report.py still exits 0 after WS2, because the candidate went to candidate/ and the canonical path is byte-untouched. Had the candidate landed on the canonical
  path, the emission code would have been broken from WS2 straight through WS4 — three phases — and WS3 would have been ratifying a contract downstream work had already run against.
  ─────────────────────────────────────────────────

  WS1 — graph schema + e3 binding

  ┌──────────────────────────┬──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
  │          Check           │                                                                                      Result                                                                                      │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ validate_graph.py        │ GREEN — 17 organs / 22 edges / 8 fractures, unchanged                                                                                                                            │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Full graph vs amended    │ GREEN                                                                                                                                                                            │
  │ schema                   │                                                                                                                                                                                  │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ lifecycle                │ approved_conditional — normalized from ADR-039's own "Approved (conditional — see Approval Conditions)", with Approval Condition 3 barring advancement to Accepted.              │
  │                          │ lifecycle_source.verbatim_status carries the source string so a reviewer can check the normalization without opening the ADR                                                     │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Posture evidence         │ Two elements, distinct paths — 114918:114-124 (materializes) vs 131945:270-276 (mint recomputes). Both read on disk, both cited_by the RCA appendix rather than code-discovered  │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ Invariants               │ All three bound, gaps sourced from RCA §7 by anchor                                                                                                                              │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ authoritative_site       │ null; authority_status: contested                                                                                                                                                │
  ├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
  │ controlled/satisfied     │ absent from the entire vocabulary — control_gaps carries minItems: 1, so a zero-gap "controlled" claim is structurally inadmissible                                              │
  │ token                    │                                                                                                                                                                                  │
  └──────────────────────────┴──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

  WS2 — candidate re-freeze

  Valid Draft-2020-12 schema, 31 required fields including all six ADR-064 governance fields and all five DEC-094-3 digests (40-hex git blobs, 64-hex SHA-256 for the binding — distinct patterns so they can't be
  confused). The ruling-side lifecycle enum independently admits approved_conditional; WS2's spec specifically warned the two schemas don't sync automatically, and it was right to.

  human_decision_required is narrowed to ADR-064 item 3's three triggers. I added a mechanical human_decision_trigger array recording which fired — otherwise the narrowing is a boolean a reviewer has to take on
  faith.

  The archive is byte-identical to the pre-re-freeze canonical (git hash-object → 9f6646b3…), which gives AC-10 a verifiable target rather than a re-typed approximation.

  Regression after all of Phase 1: validate_graph GREEN · test_steward_report 6/6 · test_validate_regression GREEN · run_golden 11/11.

  Your artifact-review gate on WS2 — the spec asks you to confirm the candidate carries all six governance fields, the five digests, the narrowed trigger, and is marked NOT authoritative. It is; the file opens
  with a CANDIDATE — NOT AUTHORITATIVE. NOT RATIFIED. banner explaining that WS3 promotes it by copying exact bytes.

  Two things worth your attention before you pass it:

  1. I did not encode AC-4's single-member next_artifact in the schema, deliberately — that rule belongs to validate_governance.py as the C5 named owner. Encoding it in both places would create two enforcement
  sites for one invariant, reproducing inv-one-theo-authority's own failure mode inside the harness. If you'd rather have belt-and-braces, say so and I'll add it, but I think one owner is the right call here.
  2. I added investigation to the route enums. ADR-065 names it in the permitted set and DEC-094-7 (corrected) says the worker may lawfully select it. The pre-re-freeze enum lacked it, so without this WS7 could
  not select investigation even though the spec says doing so is a valid pass.

✅ Phase 2 complete — WS3 gate PASSED

  The re-freeze is ratified. steward_ruling is now a versioned constitutional contract at 0.1.0.

  ┌─────────────────────┬───────────────────────────────────────────────────────────────────────┐
  │                     │                                                                       │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Commit              │ 8aff10ac                                                              │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Ratification record │ 00-authority/ORG-GRAPH-REFREEZE-RATIFICATION-RECORD.md                │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Canonical contract  │ 9f6646b3… → 06bfbfb5… (verified identical in working tree and commit) │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Archive (v0.0)      │ 9f6646b3… — byte-identical to the pre-promotion canonical             │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Gates               │ 4 passed · 5 pending                                                  │
  ├─────────────────────┼───────────────────────────────────────────────────────────────────────┤
  │ Workstreams         │ WS0, WS1, WS2, WS3 done · WS4–WS8 pending                             │
  └─────────────────────┴───────────────────────────────────────────────────────────────────────┘

  Two things I did beyond a straight promotion, both recorded on the ledger rather than absorbed silently:

  - DEC-094-13 — stripped the 38-line candidate banner and proved equivalence twice (byte-level diff + parsed-YAML comparison) instead of asserting it. A literal byte copy would have made the ratified contract
  open with "NOT AUTHORITATIVE. DO NOT LOAD AS THE CONTRACT."
  - FIND-094-B — corrected the checkpoint's false claim that the example rulings were re-pointed at the archive, then narrowed my own initial reading of its severity once I checked where _schema_errors() is
  actually called. Assigned to WS4.

  Current state is RED by design

  validate_graph.py .............. GREEN 17/22/8
  test_validate_regression.py .... GREEN
  run_golden.py .................. GREEN 11/11
  test_steward_report.py ......... RED 3/6   ← a, a2, d
  steward_report.py .............. exit 1, FAIL-CLOSED, no ruling emitted

  All three failures are one cause. WS4 closes them together.

  ---
  Next: Phase 3 — WS4 (script-test gate)

  Highest-complexity workstream in the build. Scope: emit the mechanical governance fields as graph lookups over the ratified e3 binding (never reasoned), sentinel the two judgment fields, derive
  permitted_sdlc_routes ([ADR, investigation] for e3), compute the five digests, and keep queries.py untouched. Plus the FIND-094-B re-point, and restoring 6/6.

  Two tripwires I'd watch: check a2 requires the non-governance provenance comments to survive in stdout (ADR-064 item 2 overturns comment-form for the governance tier only), and ruling_schema_sha should be
  recomputed at emission, not hardcoded to 06bfbfb5….

---
  ✅ Phase 3 complete — WS4 gate GREEN

  533e6d4d (emission) + 5a31a930 (checkpoint). Regression fully restored.

  validate_graph.py .............. GREEN 17/22/8
  test_steward_report.py ......... GREEN 6/6        ← was RED 3/6
  test_validate_regression.py .... GREEN
  run_golden.py .................. GREEN 11/11
  steward_report.py .............. exit 0, byte-stable across 3 runs

  What it emits

  ruling_schema_version:  0.1.0
  permitted_sdlc_routes:  [ADR, investigation]        # derived, not selected
  human_decision_required: true
  human_decision_trigger: [contested_or_unratified_authority,
                           frozen_decision_conflict,
                           ownership_or_semantics_unestablished]
  authority_site_facts:   observation ratified / authority contested /
                          authoritative_site null / 2 sites recorded, neither ranked
  control_coverage:       3 invariants, 8 gaps, 1 bound evidence
  required_sdlc_artifact: requires_skill_judgment     # judgment tier, correctly sentinelled

  ruling_schema_sha resolves to 06bfbfb5… — the exact blob WS3 ratified — but it's recomputed via git hash-object at emission, not hardcoded.

  acts no single-edge fact can settle, so deriving them would be inference wearing a lookup's clothes.

  The fail-closed proof arrived unstaged. In the window between the re-freeze and WS4, steward_report.py genuinely exited 1 and emitted nothing — real evidence, not a constructed fixture, that an un-upgraded
  generator meeting an upgraded contract produces no ruling rather than an ungoverned one. I also verified three lookup fail-closed sites directly: missing binding, missing fact, and a governed_by decision with
  no matching decision_binding (which refuses rather than inventing a lifecycle).

  FIND-094-B is closed. Both pre-re-freeze example rulings now state on their face that they conform to the archived v0.0 contract. Comments only, so checks b/c are untouched.

  ★ Insight ─────────────────────────────────────
  The _require() helper is the whole thesis of this exemplar in eight lines. Every governance field goes through it, so absence raises instead of defaulting to None, [], or a plausible guess. The failure this
  build exists to represent — inv-one-theo-authority — happened because two sites each computed a value that should have been looked up from one owner. A generator that silently defaults a missing lifecycle would
  be committing the same sin inside the harness meant to detect it.
  ─────────────────────────────────────────────────

  Next: Phase 4 — WS5, Governance Validator

  The checkpoint flags this as the build's single most likely drift site. It's scope-bound to this one exemplar ruling in code and docstring; a general multi-fracture validator is FIB §13-deferred and must be
  refused (AC-9).

  WS4's gate proved the positive contract only. The mutations it accepts and cannot catch — all owed to WS5 — are recorded in the checkpoint: non-null authoritative_site without resolvable ratified_by (AC-3),
  required_sdlc_artifact outside the permitted set or multi-member next_artifact (AC-4), a cited section that doesn't support the normalized claim (C2 predicate 4), incompatible digest combinations (C6), and a
  moved oracle (C9). WS4 records digests; it doesn't adjudicate them. Note C2 is five predicates, not four.

---

# ✅ Phase 4 complete — WS5 gate GREEN

`19358220` (validator) + `c3722a25` (checkpoint). Six of eight workstreams done.

```
validate_graph.py .............. GREEN 17/22/8
test_steward_report.py ......... GREEN 6/6
test_validate_regression.py .... GREEN
run_golden.py .................. GREEN 11/11
validate_governance.py ......... GREEN 0 errors / 0 triggers / 9 standing obligations
steward_report.py .............. byte-stable, governance layer active
```

## The C5 named owner

`validate_governance.py`, called from exactly two sites, owning every rule once. Its most consequential design choice is **three result channels that can't be collapsed**:

| Channel                   | Meaning                                         |
| ------------------------- | ----------------------------------------------- |
| `errors`                  | Fail-closed — halts the ruling                  |
| `human_decision_triggers` | Mechanically detected, routed to a human (C2.5) |
| `review_obligations`      | **Not mechanically decidable at all** (C2.4)    |

C2.4 — *does the cited section actually support the claim?* — can never be mechanically satisfied. It's a standing WS8 obligation and deliberately does **not** set `human_decision_required`; firing that boolean every run would quietly undo ADR-064's narrowing.

## WS5 found a real defect in its own first draft

**FIND-094-C.** My initial C2.5 check asked whether `verbatim_status` appeared as a substring in the cited file. It **passed** a rounded-up `lifecycle: accepted` — because the word "Accepted" occurs inside ADR-039's own Approval Condition *forbidding* advancement to Accepted. A control that looked right and caught nothing.

I only found it because I ran the negative probe instead of assuming the predicate worked. Replaced with a normalization predicate that derives what the source's words actually support; it now catches the blunt attack, the subtle "truthful quote + rounded declared value" variant, downgrades, ambiguous wording (escalates rather than guesses), and fabricated quotes.

`★ Insight ─────────────────────────────────────`
Worth generalizing: **a presence/substring probe is almost never a semantic check.** The string you grep for very often appears in the sentence *prohibiting* the thing you're testing. Here the prohibition itself defeated the check meant to enforce it — a control that would have shipped GREEN and inert.
`─────────────────────────────────────────────────`

Both debts the Phase-1 scope-honesty note recorded as owed to WS5 are now closed: rounded lifecycle (C2.5) and non-null `authoritative_site` (AC-3). **14 negative code paths** verified to fire for their own reason.

Two boundaries held: AC-4 cardinality lives only in the validator, never also in the schema — two owners for one invariant is `inv-one-theo-authority`'s own failure mode. And a missing `governance_binding` is *not* an error, so the negative fixture gained **zero** governance errors and still fails only for its own reasons (DA CONS-4).

## Next: Phase 5 — WS6, Fixtures + Test Harness (`test-pass`)

The five-state proof plus four negative fixtures, each asserting **its own `expected_error` substring** — a bare nonzero exit is satisfiable by an unrelated crash. WS5's error strings are prefixed `[C2.1]`/`[C6]`/`[AC-3]`/`[SEC-T2]` etc. specifically to give WS6 unambiguous targets.

Two tripwires recorded in the checkpoint: the harness is a plain script (`raise SystemExit(main())`), **not pytest** — `pytest -q` returns rc=5 unconditionally here (DA VER-3). And WS6 must not relax `assert_exemplar_scope()` to reach its fixtures; DEC-094-6 barrier 1 means fixtures are fed to the validator directly as parsed docs, never loaded as the real graph. A fixture needing the guard loosened is a fixture designed wrong.

## Phase 5 complete — WS6 gate GREEN

`★ Insight ─────────────────────────────────────`
**The negative direction found two real bugs, which is the whole reason it exists.** WS5's validator returned 0 errors on the real graph — but the real `e3` has `authoritative_site: null`, and `check_ac3_authority_pin` returns at its *first* branch on null. The entire non-null limb had never executed. The moment a fixture supplied a genuine authority, two coupled defects surfaced: the validator read `ratified_by` as a string while `organism.schema.json` declares it an **object**, and the emitter passed that object into the ruling contract's **string**-typed field. Together they made DEC-094-6's "lawful lift" path — the escape hatch ADR-065 requires so the rule doesn't go stale after a real authority decision — unreachable from any schema-valid binding.

**"Rejected for its own reason" needed a second half.** DA CONS-4 asks that each fixture fail for its named reason, not merely fail. I added `max_errors: 1` alongside `expected_error`: a fixture that trips eight checks hasn't isolated the one it names, even if its substring appears. All five negatives are sole-error.

**A green harness proves nothing until a defect turns it red.** So I ran nine mutation probes — disabling the AC-3 pin, the AC-4 route contract, lifecycle normalization, the `self_validate` wiring, `_require`, the scope guard, and smuggling a loadable graph into `fixtures/`. Every probe turned its named check RED. Without this step I'd be reporting 8/8 with no evidence any check was load-bearing.
`─────────────────────────────────────────────────`

**Delivered** (`tools/organism-graph/`):

| Artifact                                                 | Content                                                                             |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `test_governance_binding.py`                             | 8-check harness, plain-script idiom (no pytest, per DA VER-3)                       |
| `fixtures/state4/e3-ratified-authority.fixture.yaml`     | Ratified authority accepted — **and proven conditional** by stripping `ratified_by` |
| `fixtures/state1/e3-accepted-unimplemented.fixture.yaml` | `accepted` + `absent` — proves lifecycle and posture are independent axes           |
| `fixtures/negative/01–05`                                | One per RFC §4.3 class + AC-4 cardinality; each sole-error                          |
| `golden_questions.yaml`                                  | AC-3 authority pin promoted into the standing eval (11 → 12)                        |

Containment is proven, not asserted: `load_graph()` **fails closed** on every fixture (they're governance fragments, not constitution mirrors). Leakage is rejected on *both* routes — the site alone, and the site carrying its own credentials.

**Regression sweep — all GREEN:**
```
validate_graph.py          17 organs / 22 edges / 8 fractures
validate_governance.py     0 errors / 0 triggers / 9 review obligations
test_validate_regression   GREEN
run_golden.py              12/12   ← was 11/11 (new authority-pin question)
test_governance_binding    8/8     ← new
test_steward_report.py     7/7     ← was 6/6 (new check f)
steward_report.py          exit 0, byte-stable, output unchanged
```

**Three things you should weigh before approving:**

1. **WS6 edited WS4 and WS5 outputs** (`steward_report.py`, `validate_governance.py`) — outside its declared output list. I judged this required: AC-3 explicitly demands the ratified-authority path work, and writing the fixture in the string form would have been bending the fixture to accommodate the bug. Logged as FIND-094-C.
2. **Two regression targets moved** — `run_golden` 11/11 → 12/12 and `test_steward_report` 6/6 → 7/7. Both intentional; the checkpoint's old numbers are superseded.
3. **A vocabulary correction:** the WS6 criterion says `accepted + not_implemented`, but no `not_implemented` member exists — the enum is `[implemented, partially_implemented, bypassed, absent]`. I used `absent` rather than invent a token outside the frozen contract.

I also added a **fifth** negative fixture (multi-member `next_artifact`) beyond the four required classes: fixture 04 tests route *membership* only, so a validator that never counted would pass it — and the two-member handoff is schema-valid by design, catchable only by the semantic layer.

---

```
[GATE] WS6 — test-pass                                     Phase 5 → 6
Checks:      8/8 governance · 9/9 mutation probes bite
Regression:  6/6 targets GREEN
Next:        WS7 — The One Exemplar Governance Ruling (gate: artifact-review)
```

WS7 runs the `constitutional-graph-steward` worker over WS4's mechanical stdout as blind input. Its route selection is the worker's own judgment over `[ADR, investigation]` — FIB §10 forbids preordaining `[ADR]`, so I won't fix it in advance.

Approve Phase 6? **[y / n / edit]** — nothing is committed yet; say the word and I'll commit WS6 first. 

