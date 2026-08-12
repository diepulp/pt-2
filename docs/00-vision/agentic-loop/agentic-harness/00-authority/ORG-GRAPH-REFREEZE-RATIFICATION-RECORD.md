# ORG-GRAPH RE-FREEZE RATIFICATION RECORD

**Artifact ratified:** `STEWARD-RULING-SCHEMA-v0` — governance retrofit re-freeze
**Ruling-schema version:** `0.1.0` (was: unversioned, retroactively designated `0.0`)
**Date:** 2026-08-12
**Ratifier:** Vladimir Ivanov (human, sole maintainer)
**Authority:** FIB-org-graph-governance-retrofit §6 / §11; ADR-064 Decision items 1–4
**Gate:** EXEC-094 WS3 `decision-approved` — HUMAN constitutional act
**Verdict:** **RATIFIED**

---

## 1. What was ratified

Promotion of the WS2 candidate body to the canonical contract path.

| | Path | git blob |
|---|---|---|
| Candidate (source of bytes) | `40-deliverables/candidate/STEWARD-RULING-SCHEMA-v0.candidate.yaml` | `9e58d24e9b753624041380a3232ad56781ed6a87` |
| Canonical **before** | `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` | `9f6646b309971290a6a42082f0cd7e45f60e14dc` |
| Canonical **after** | `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` | `06bfbfb582e2b0f1b6b51562aa4c39c54a37be72` |
| Pre-re-freeze contract, preserved | `40-deliverables/archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml` | `9f6646b309971290a6a42082f0cd7e45f60e14dc` |

The archive blob is **byte-identical** to the pre-promotion canonical blob — verified by
`git cat-file -p` comparison, not asserted. Pre-re-freeze rulings remain valid under their
original contract at that path (AC-10 / DEC-094-5).

`required` grows **20 → 31** fields. Nothing was deleted. Diff: **+323 / −8**.

## 2. ADR-064 Decision items — realization

| Item | Realized |
|---|---|
| **1** — governance tier as formal fields | `governing_decisions`, `control_coverage`, `authority_site_facts`, `permitted_sdlc_routes` (mechanical); `required_sdlc_artifact`, `selected_route_reason` (judgment). Terminology as ADR-064 mandates: `authoritative_site`, `authority_status: ratified\|contested\|provisional`, `superseded_by` carried separately, plus `authority_scope` / `ratified_by` / `effective_from`. **No `canonical_author` token exists in the contract.** |
| **2** — overturn DEC-BUILD-1 comment-form | Governance provenance is validated schema fields, not inline comments. Scoped to the governance tier only; DEC-BUILD-1 is untouched everywhere else. |
| **3** — narrow `human_decision_required` | Narrowed to the three triggers. Additionally admits a mechanical `human_decision_trigger` enum array (`contested_or_unratified_authority` / `frozen_decision_conflict` / `ownership_or_semantics_unestablished`) so the narrowing is **auditable against graph facts rather than asserted by a boolean**. |
| **4** — content-hash tamper-evidence | Five digests: `ruling_schema_sha` (40-hex git blob), `governance_binding_sha` (64-hex SHA-256 over canonical `yaml.safe_dump(sort_keys=True)` of the extracted `e3` sub-document), `oracle_rca_revision`, `oracle_base_revision`, and the pre-existing `graph_artifact_sha`. Byte sources pinned per DEC-094-3. The 40-hex/64-hex pattern split is deliberate: a git blob SHA and a content digest can never be silently interchanged. |

## 3. Scope of this act — and its limits

**This act DOES:**
- Admit the governance tier into the frozen `steward_ruling` contract as required fields.
- Make `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` the authoritative contract at version `0.1.0`.
- Serve as the semantic-extension admission gate for the harness-internal governance vocabulary
  (ADR-064 Consequences; the vocabulary is **not** a runtime SRL term set — see the checkpoint's
  `gov010_srl_check` rationale).

**This act does NOT:**
- Assign any `authoritative_site`. Authority for `meaning-accrual-basis` remains **contested**;
  `authoritative_site` stays `null`. Resolving it is a separate §11 human act (ADR-065).
- Ratify any remediation, any implementation, or any workstream output downstream of WS3.
- Make the graph a source of authority. Map-federation holds (FIB §12): the ADR corpus, SRM, and
  SDLC taxonomy remain their own single sources of truth. The graph reports **binding-present,
  never binding-correct** (FIB §4).
- Waive, weaken, or revisit SEC C2 / C5 / C6 / C9, which remain `fail_closed` and fully in force.

## 4. Deviation from the literal EXEC-094 wording — de-bannering

EXEC-094 WS3 words the promotion as a byte-for-byte copy. Applied literally, that installs the
candidate's 38-line header — which reads
`CANDIDATE — NOT AUTHORITATIVE. NOT RATIFIED. DO NOT LOAD AS THE CONTRACT.` — at the top of the
ratified constitutional contract, and also carries a factually incorrect line (§6, FIND-094-B).

**Ruled by the ratifier (option "Ratify — strip banner only"):** strip **only** lines 1–38, the
candidate banner. Every remaining byte is copied unaltered. No re-authoring occurred.

Two independent proofs were executed before this record was written:

1. **Byte-level.** `tail -n +39 <candidate> | diff - <canonical>` → **identical, zero differences**.
2. **Semantic.** `yaml.safe_load(candidate) == yaml.safe_load(canonical)` → **True**, confirming the
   stripped lines were purely comments and no parsed content changed. `required` = 31 in both.

The anti-drift intent of "no re-authoring" is therefore preserved in substance: the ratified body
differs from the reviewed candidate by a comment block and nothing else, and that claim is proven
mechanically rather than asserted.

## 5. Preconditions verified at the gate (all PASS)

```
Candidate is a valid Draft-2020-12 schema ............ PASS  (31 required fields)
Canonical path untouched before this act ............. PASS  (blob 9f6646b3 == archive blob)
Archive == pre-re-freeze bytes ....................... PASS  (git cat-file comparison)
No downstream WS ran against the candidate ........... PASS  (validate_governance.py, fixtures/,
                                                        test_governance_binding.py all absent)
validate_graph.py .................................... GREEN 17 organs / 22 edges / 8 fractures
test_steward_report.py ............................... GREEN 6/6
test_validate_regression.py .......................... GREEN
run_golden.py ........................................ GREEN 11/11
```

The third line is the structural enforcement of "no agent self-authorizes": WS2 was barred from
writing to the canonical path, so no consumer could have loaded the amended contract. This is
enforced by file layout (DA VER-9 / DEC-094-10), not by trust.

## 6. FIND-094-B — recorded, assigned to WS4

**Statement.** The checkpoint and the candidate banner both assert that the two base-arc example
rulings "are re-pointed" at `archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml`. **They are not.**
The archive file exists but is referenced by nothing on disk. `test_steward_report.py:61` still
resolves `RULING_SCHEMA_PATH` to the canonical path.

**Severity — narrowed after empirical check.** The initial reading of this finding (that promotion
would invalidate the two example rulings) is **incorrect and is corrected here on the record**.
`_schema_errors()` is invoked at exactly one site, `test_steward_report.py:150`, against the CLI's
stdout. The example rulings (`:168`, `:169`, `:184`) are deep-equal and structurally compared, never
schema-validated. Post-promotion this is empirically confirmed: checks **b** and **c**, the two that
read the examples, both still pass.

The archive is therefore **provenance, not load-bearing regression protection** at the current
harness. The inaccurate wording still stands as a defect and is corrected by this record.

**Disposition:** assigned to **WS4** (ratifier's ruling). WS4 additionally re-points the example
rulings at the archived v0.0 contract so the stated AC-10 mechanism matches disk.

## 7. Expected post-promotion state (verified, not predicted)

```
validate_graph.py .............. GREEN 17/22/8
test_validate_regression.py .... GREEN
run_golden.py .................. GREEN 11/11
test_steward_report.py ......... RED 3/6   — checks a, a2, d
steward_report.py .............. exit 1, FAIL-CLOSED, no admissibility.decision emitted
```

All three RED checks share one cause: `steward_report.py` self-validates before emitting and cannot
yet produce `permitted_sdlc_routes` / `required_sdlc_artifact` / `selected_route_reason`. **This is
the re-freeze working as designed** — an un-upgraded generator meeting an upgraded contract emits no
ruling at all rather than an ungoverned one. WS4 (Phase 3) closes it.

> **ANTI-REQUIREMENT.** This must NOT be "fixed" by making the governance fields optional. Doing so
> silently defeats the re-freeze (DEC-094-5) and would convert a fail-closed contract into a
> permissive one while appearing green.

## 8. Governance state unchanged by this act

| Item | State | Note |
|---|---|---|
| **C8** (branch protection / CODEOWNERS) | **deferred on record** | SEC-NOTE Disposition Amendment 1, 2026-08-12. NOT satisfied. Configuring it is an anti-requirement. 4 revisit triggers active. |
| **FIB** | ratified 2026-08-12 | Scope boundary only. Did not perform this §6 re-freeze — **this record does.** |
| **RCA** | ratified 2026-08-12 | Observation-scoped per ADR-065. Assigns no authority site. |
| **C2 / C5 / C6 / C9** | `fail_closed`, in force | Untouched by this act. |

---

**Recorded by:** EXEC-094 WS3, build-pipeline, 2026-08-12.
**Next gate:** WS4 `script-test` (Phase 3) — mechanical governance emission.
