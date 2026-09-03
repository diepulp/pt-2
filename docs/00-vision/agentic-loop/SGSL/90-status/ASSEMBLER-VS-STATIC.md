Grounded in the artifacts. Here's the contrast, with the important correction up front: **the raw field-set difference is misleading.** Nine fields aren't lost, they're relocated (`authority_status` → `authority_state.authority_status`, `traversal_evidence` → `evidence`, `request` → `subject`, and so on). Fifteen are genuinely absent, and they fall into four very different classes.

---

## 1. The two artifacts answer different questions

|              | **Static steward ruling**                                        | **Lane 1 + assembler envelope**                |
| ------------ | ---------------------------------------------------------------- | ---------------------------------------------- |
| What it is   | A *terminal ruling* — an adjudicated verdict                     | A *briefing* — governed facts, no verdict      |
| Produced by  | `steward_report.py` CLI **+ the worker skill reasoning over it** | one in-process function call                   |
| Fields       | 32                                                               | 23                                             |
| Answers      | "What should we do about `e3`, and under what containment?"      | "What does current governance say about `e3`?" |
| Reproducible | No — judgment fields are skill-authored                          | Yes — deterministic, same input → same bytes   |
| Currency     | Point-in-time snapshot                                           | Live against the graph on every call           |

The static ruling **decides**: `required_sdlc_artifact: ADR`, `admissibility.decision: admit_with_containment`, 4 explicit exclusions, a containment list, `next_artifact: [ADR]`.

The envelope **cannot decide**, by construction. All four judgment fields are `None` on every call, and no parameter exists that could fill them.

---

## 2. What the harness genuinely gained

**a. The mechanical tier became reproducible.** Previously, getting governance facts for `e3` meant running a CLI *and* a skill reasoning pass. The reasoning pass is non-deterministic and costs an LLM call. Now the facts come back identically every time, for free. That is a real change in kind, not degree.

**b. Machine consumability.** A program receives a typed `SemanticMediationResult`, not prose to parse. This is the actual Lane 2 prerequisite — and it is why the assembler existed at all.

**c. The judgment firewall became structural rather than conventional.** This is the strongest gain and worth stating precisely. In the static ruling, `required_sdlc_artifact` stays honest because the *skill is told* not to preordain it. In the envelope, `evaluate_seam`'s type has **nowhere to put a selected route at all**, and the assembler has no code path that could populate the four judgment fields. Convention → structure. You cannot violate it by mistake.

**d. Liveness.** The static ruling was true on 2026-08-12. The envelope is true now.

**e. One call replaced a call sequence.** Every consumer previously re-implemented the composition and independently decided what "the whole picture" meant.

---

## 3. What the envelope does *not* carry — verified, four classes

| Class                       | Fields                                                                                                                                                                  | Verdict                                                                                               |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| **Judgment / adjudication** | `admissibility` (decision, admitted_scope, explicit_exclusions, containment), `next_artifact`, plus `required_sdlc_artifact` / `selected_route_reason` present-but-null | ✅ **Correct by design** — ADR-066, DEC-096-2. Not a defect.                                          |
| **Regulation scalars**      | `temporal_posture`, `failure_visibility`, `obligation_status`, `recovery_owner`                                                                                         | ⚠️ **Coverage gap.** These are *mechanical* facts. Nothing about the judgment boundary excludes them. |
| **Hazard context**          | `known_fractures`, `observed_sibling_hazards`                                                                                                                           | ⚠️ Same — mechanical, absent.                                                                         |
| **Tamper-evidence**         | `graph_artifact_sha`, `governance_binding_sha`, `ruling_schema_sha`, `oracle_base_revision`, `oracle_rca_revision`                                                      | ⚠️ **The most consequential gap.** See below.                                                         |

**On the digests specifically.** The static ruling carries `graph_artifact_sha: 3276334b…` — content hashes of the graph, the binding, and the schema. The envelope carries only version *strings* (`graph_version: 0.1.0`), which do not change when artifact content changes. A consumer of the envelope **cannot detect that the underlying graph moved** while the version stayed put.

How much this matters depends on one thing: *does the envelope get persisted?* For a live in-process call, low. **For Lane 2 — a coordination plane with a case blackboard that stores and passes envelopes around — it becomes material.** That is the right place to raise it, and I'd hand it forward to the Lane 2 directive rather than treat it as an EXEC-096 defect.

---

## 4. Pros and cons, weighed

**Static ruling — keep because:**
it is actionable (a verdict plus containment rules), human-auditable in a PR, self-contained, tamper-evident, and it is the artifact a human actually *signed*.

**Static ruling — limits:**
non-reproducible (judgment is skill-authored), stale on write, expensive to regenerate, and you cannot get the facts without also getting the verdict.

**Envelope — keep because:**
deterministic, live, typed, cheap, schema-validated on *every* path including failure, and structurally incapable of authoring judgment.

**Envelope — limits:**
cannot act on anything; one subject only (`e3`); missing the mechanical facts and digests above; and its efficacy evidence is a self-authored confirmation test, not a demonstration that any consumer works better.

---

## 5. The boundary ruling — as authority

**These are complementary, not competitive. The assembler did not replace the static report; it split the report along the mechanical/judgment seam and shipped the mechanical half.** The judgment half still requires the `constitutional-graph-steward` worker skill. A session that reads "we have an assembler now" as "we no longer need the Steward" has collapsed core distinction #3 (mechanical tier vs judgment tier) and should be corrected.

Two scope answers, since both will come up:

- **Adding the regulation scalars / fractures / digests to the envelope is not an EXEC-level fix.** `SemanticMediationResult`'s shape is the Gate H9 ratified contract. Amending it is a re-ratification act — and there is direct precedent: Gate H9 was already re-ratified once, adding four fields after an oracle-congruence check found the same class of gap. Route to a human ratification, not to a build.
- **None of this opens Lane 2.** Lane 2 remains behind `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 and needs its own ratified directive. The assembler is a Lane 2 *prerequisite*, and completing a prerequisite is not entry.

`★ Insight ─────────────────────────────────────`
**The coverage gap and the judgment gap look identical from the outside and are opposite in nature.** Both show up as "the envelope has less than the ruling." But the four judgment fields are absent *because absence is the guarantee* — that is the product. The regulation scalars are absent because nobody enumerated them against the ruling when the contract was frozen. One is a feature you must never fix; the other is a gap you may only fix by re-ratification. Telling them apart requires knowing *why* each field is missing, which no field-count diff will ever tell you.

**This is the same defect class Gate H9 already caught once.** The re-ratification that added `affected_organs`/`affected_edges`/`affected_meanings`/`implicated_invariants` happened because someone compared the contract against the oracle *by hand* and found facts the PRD required but no field carried. The four regulation scalars are that same check, run against a different source artifact, not yet performed. I'd treat this comparison as evidence that the check is worth repeating systematically — contract vs. ruling, field by field — rather than opportunistically.
`─────────────────────────────────────────────────`

If it's useful I can run that systematic check now: every mechanical field in the v0.1.0 ruling contract against the Gate H9 envelope, classified as *relocated / correctly-excluded / gap*. That produces a finding for a future ratification rather than a change — which is the only thing this skill is permitted to hand you.