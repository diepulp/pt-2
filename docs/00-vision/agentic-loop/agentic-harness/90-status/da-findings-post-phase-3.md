I now have everything I need. The delivered artifacts are substantively correct, but the **validator under-enforces the brief's own acceptance spec** — which matters because "gate_passed" was claimed on this validator. Here is the retrofit audit.

---

# Devil's Advocate — Retrofit Audit: PRD-H-P2 Organism Graph Sidecar + Validator

**Mode:** Retrofit (work already delivered in commit `eeea500b`; no DA pass ran at build time). Attack surface is the *delivered artifacts* — `D3LT-ORGANISM-GRAPH-v0.yaml` + `validate_graph.py` — measured against the brief's acceptance criteria (§3 FR, §5 gate, §4 SC-M/SC), not the plan.

**Scope note:** This is local-only harness governance tooling — no `casino_id`, no RLS, no RPC, no prod surface. Sections 4 (Threat Model), 6 (Perf), and the tenancy/AuthZ default checks are **N/A** and marked so. Severity ceiling is realistically P1: the failure mode here is *a governance gate that green-lights a wrong mirror*, not a prod/tenant break.

---

## 0) Executive Verdict

**Ship w/ gates.**

The delivered sidecar is genuinely correct on content: it mirrors all 17 organs, all 22 edges (e1–e22), all 8 fractures (f-1–f-8) with zero invention; the RS→Loyalty (e3) exemplar carries exactly the disputed-authorship / absent-regulation / null-recovery / contested-authority shape SC-1/SC-2 demand; SC-3 L-codes (L-03/06/07) and SC-4 `deferred_slice` sub-scopes are present; the FR-4 negative test really rejects (8 errors, dangling `to`). That all survives attack.

**But the validator enforces a subset of the acceptance spec, and it introduces a third representation of the constitution's inventory.** The green exit that justified `Phase 2 gate_passed` does **not** mechanically prove SC-M3, SC-M5, SC-3, or SC-4 — those passed by author discipline, not by the gate. Today's yaml is clean *because a careful human built it*, not because the gate would have caught a regression. For a governance artifact whose entire value proposition is "the local gate that makes the sidecar trustworthy" (§2.1), that is the finding.

---

## 1) Critical Breaks (P0)

**None.** No P0 exists for local, human-authored, non-prod harness tooling with no tenancy/security surface. The P0 rubric (prod break, tenant escape, data corruption) has no reachable path here. This survives attack because the sidecar is static, never agent-mutated (§3.2), and touches no runtime.

---

## 2) Ambiguities & Missing Decisions (P0/P1)

- **Is the empty-diff supposed to be bidirectional or not?** §5.2 says "sidecar {organs, edges, fractures}… **must equal** the markdown's" and §6.2 says "**no more, no less**." The validator implements only *no less*. **Commit to one:** either the gate enforces both directions (fix Finding 3.1) or the brief stops claiming "empty-diff."
- **What is the authoritative inventory source the gate diffs against — the constitution markdown, or the validator's hardcoded sets?** Right now it's the Python constants (Finding 3.2). Decide: markdown is source of truth → derive; or constants are an accepted transcription → declare the deviation and add a binding test.
- **Are SC-M3 / SC-3 / SC-4 "gate" items or "manual acceptance" items?** §5.2/§5.3 list them under the Phase-2 *gate*, but the gate script checks none of them. Pick: promote to mechanical checks, or relabel them "manual sign-off" so `gate_passed` doesn't over-claim.
- **`impl_unproven` or `implemented_unproven`?** §4 SC-M3 vocabulary vs the delivered e18. One is canonical (whatever constitution §4 uses); the other is drift.

---

## 3) Implementation Gaps (the core of this retrofit)

### 3.1 — [P1] The gate cannot detect invention (SC-M5 unenforced)
`check_tier_a_completeness` (validate_graph.py:187-195) computes only `EXPECTED_ORGANS - organs`, `EXPECTED_EDGES - edges`, `EXPECTED_FRACTURES - fractures` — the *missing* direction. It never computes `organs - EXPECTED`. 
- **Symptom:** an invented organ/edge/fracture beyond the constitution passes green.
- **Root cause:** SC-M5 ("no invention") and the §6.2 headline mitigation for the "mirror over-reach (invention)" risk are simply not coded.
- **Evidence:** grep for the reverse diff returns nothing; only line 187 does subtraction, one-way. Today's yaml happens to be invention-free (I verified: `set(organs) - EXPECTED == ∅`) — by author discipline, not by gate.
- **Minimal fix:** add `for extra in (organs - EXPECTED_ORGANS): rep.err(...)` for organs, edges, and fractures.
- **Acceptance test:** inject a bogus `zz-invented-service` organ node → validator must go RED.

### 3.2 — [P1] The validator is itself a third source of truth for the inventory
`EXPECTED_ORGANS/EXPECTED_EDGES/EXPECTED_FRACTURES` (validate_graph.py:61-70) are hand-transcribed Python literals.
- **Symptom:** the brief claims an "empty-diff between **markdown** and sidecar" (§5.2 L100, §6.2 L123). The gate actually diffs sidecar-vs-Python-constant. There are now **three** copies of the inventory — constitution md, sidecar yaml, validator constants — any two of which can diverge.
- **Root cause:** this is the exact split-brain pathology the program exists to prevent, re-created inside the tool meant to prevent it. If the constitution gains organ #18, the gate passes at 17 **and would actively REJECT the honest 18-organ mirror** — the gate would fight its own source.
- **Minimal fix (MVP-sane):** don't over-build a markdown parser now — add (a) a doc-comment binding the constants to the constitution section numbers, and (b) a lightweight self-test that re-extracts the §2.x/§3.1/§5 ids from the markdown and asserts equality with the constants, logged as a known transcription point. Long-term: derive `EXPECTED` from the markdown directly.
- **Acceptance test:** add organ #18 to a fixture constitution → the binding test fails, forcing the constant update in lockstep.

### 3.3 — [P1] SC-M3 (regulatory topology completeness) has zero enforcement
§5.2 lists "full §4 regulatory topology (SC-M3)" as a gate item. No check references topology / status-coverage.
- **Symptom:** only ~10 edges carry `regulation.status`; whether that equals the set §4 classifies is unverified. Drop a §4-classified seam's regulation block and the gate stays green (as long as `constitutional` isn't `true` for it).
- **Minimal fix:** enumerate the §4-classified edge ids; assert each carries a `regulation` block with `status` ∈ the vocabulary.
- **Acceptance test:** strip regulation from a §4 seam → RED.

### 3.4 — [P2] "No orphan authority" is weaker than the spec wording
`check_evidence` (line 137-154) verifies evidence[] is non-empty and each `path` resolves on disk. §5.2/FR-3 say each node/edge "traces to a **card in the ratified markdown**."
- **Symptom:** a node citing only, say, `services/loyalty/crud.ts` passes "no orphan authority" without any constitution anchor.
- **Note:** the evidence-bound NFR (§3.2) explicitly *wants* real repo paths, so this may be intended — but then §5.2's "traces to a card in the ratified markdown" over-claims. **Reconcile the words with the check** (either require ≥1 evidence path under the constitution, or soften the §5.2 wording).

---

## 4) Threat Model & Abuse Cases

**N/A.** Local, static, human-authored artifact. No auth path, no tenant boundary, no injection surface, no replay. The one adversary that matters — *a careless future editor silently corrupting the mirror* — is covered by Findings 3.1/3.3 (the gate should be that adversary's tripwire and currently has blind spots).

## 5) Data Model & Invariants

Invariants the sidecar must preserve, and their enforcement status:

| Invariant                                                                         | Enforced?                                                                                                                          |
| --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Every edge `from`/`to`/`fractures[]` resolves                                     | ✅ `check_referential_integrity`                                                                                                   |
| Every node/edge has ≥1 on-disk evidence path                                      | ✅ `check_evidence`                                                                                                                |
| `constitutional:true` ⇒ `regulation` block                                        | ✅ `check_constitutional_edges`                                                                                                    |
| `unknown`/`disputed` retained but authority-ineligible (no `authoritative` field) | ✅ `check_confidence_authority` — correctly a *note*, never an error; matches frozen-schema `additionalProperties:false` reasoning |
| **Inventory = constitution (no more, no less)**                                   | ⚠️ *no more* unenforced (3.1); diffed against constants not md (3.2)                                                               |
| **Regulatory topology complete**                                                  | ❌ unenforced (3.3)                                                                                                                |
| e3 exemplar shape (disputed / absent / null / contested)                          | ✅ `check_tier_b_exemplar` — verified live: `e3 conf=disputed, reg.status=absent, recovery=None, auth=contested`                   |

The first four survive attack cleanly — that's real, well-built work.

## 6) Performance & Operability

**N/A** (single-file local validation, sub-second). One operability note: the validator hardcodes `parents[2]` and the `40-deliverables/` path (lines 52-57) — it silently depends on the 2026-07-08 reorg layout. If the harness dir moves again, the gate breaks opaquely. P3.

## 7) Test Plan Holes

- **No positive-regression fixtures.** There is a negative fixture (`negative-test.yaml`, confirmed working) but no fixture proving each Tier-A/B check *fires* on a targeted mutation. The gate's own correctness is untested. Add minimal fixtures: (a) invented organ → expect RED (currently would be **GREEN** — 3.1); (b) missing §4 regulation → expect RED (currently GREEN — 3.3); (c) e3 with two `confidence:explicit` authors → expect RED.
- **SC-3/SC-4 have no test** because they have no check (Finding 2 decision needed).
- The FR-4 negative test asserts *rejection* but not *which* rule fired — it passes as long as any of 8 errors trips. If referential integrity regressed, the negative test could still "pass" for the wrong reason. Consider asserting the expected error category.

## 8) Scope Creep Detectors

Clean. The brief resisted the obvious over-reach (ALIGN-001 widened *projection* to full-mirror but held *ruling* scope singular for P4; no traversal/ruling leaked into P2 content). **Cut list: none.** If anything, the retrofit reveals the opposite of creep — the *gate* was scoped narrower than the acceptance spec it backs.

## 9) Patch Delta (Minimal Remediation)

1. Add reverse-diff (`organs - EXPECTED`, edges, fractures) → RED on invention. **[3.1, P1]**
2. Bind `EXPECTED_*` to the constitution: self-test re-extracts ids from the markdown and asserts equality. **[3.2, P1]**
3. Add SC-M3 check: each §4-classified edge carries a `regulation.status` from the vocabulary. **[3.3, P1]**
4. Decide SC-3/SC-4: add presence checks *or* relabel them "manual acceptance" in §5.3 so `gate_passed` stops over-claiming. **[§2 ambiguity, P2]**
5. Reconcile "no orphan authority" wording with the actual on-disk-path check (§5.2 / FR-3). **[3.4, P2]**
6. Add positive-regression fixtures for each Tier-A/B check (invention, missing-regulation, clean-dual-authorship). **[§7, P2]**
7. Normalize the status token: `impl_unproven` vs `implemented_unproven` — align brief §4, yaml (e18), and schema enum. **[P3]**
8. Stamp the brief header **"Phase 2 — CLOSED / gate_passed (ledger); retained as historical acceptance record"** and fix §7's "build-pipeline generates the Phase-2 EXEC" so the pipeline can't re-execute finished work. Update the stale §2.1 "no networkx yet" and §1 "current_actionable_phase = Phase 2" lines (ledger says `phase_4_steward_ruling`). **[P3, retrofit hygiene]**

## 10) Questions to Block Sign-Off

1. Is the inventory gate meant to diff against the **constitution markdown** or is the hardcoded constant set an accepted transcription? (Determines 3.2 fix depth.)
2. Are SC-M3 / SC-3 / SC-4 **gate** obligations or **manual** ones? `gate_passed` currently rests on a validator that checks none of them.
3. Is "no orphan authority" satisfied by *any* on-disk evidence path, or must ≥1 path point at the constitution? The code and the §5.2 wording disagree.
4. Given P2 is `gate_passed` and P3 is already delivered — should this brief be frozen as a historical record so no EXEC is regenerated from it?

---

**Bottom line:** The deliverable content is correct and the four core FR-3 checks are well-implemented — this is not a "looks good but is broken" artifact. The gap is narrower and more insidious: the **gate is weaker than the acceptance spec it certifies**, and it quietly re-instantiates the split-brain (a third inventory copy) that the whole program exists to eliminate. The mirror is right today by human care; the tooling wouldn't stop it from going wrong tomorrow. Close Patches 1–3 and the gate becomes as trustworthy as the brief claims it already is.

Want me to implement Patches 1–3 against `validate_graph.py` (plus the regression fixtures in Patch 6)? They're ~30 lines and I can prove each with a red/green fixture.