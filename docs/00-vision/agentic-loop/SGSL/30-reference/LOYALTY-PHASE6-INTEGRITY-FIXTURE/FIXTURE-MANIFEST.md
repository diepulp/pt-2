---
artifact: empirical test fixture — governance-integrity oracle for the harness upgrade
source: docs/00-vision/loyalty-canonization (Phase 6 on INTEGRITY HOLD; directive `90-status/fail-hold-disposition-phase-6.md`)
consumer: Org-Graph Observed-Plane Retrofit (`../../20-plans-briefs/HARNESS-DIRECTION-AMENDMENT-01-ORG-GRAPH-RETROFIT-PLAN.md`), a second oracle beside AM-7
date: 2026-09-18
status: FROZEN oracle v1.0.0; evidence gathering OPEN (installment 1)
---

# Loyalty Phase-6 Integrity Fixture

## 1. Purpose

- **What failed.** Phase 6 is on hold because the single-agent, local-evidence workflow could not show that a locally coherent ruling is globally coherent with the application's semantic and service graph (the fail-hold disposition).
- **What this fixture provides.** Real defects with fixed inputs, a frozen answer key, and blinding rules, so the harness upgrade can be scored on *rediscovery*, not on description.
- **Acceptance criterion (from the disposition).** Given the pre-sweep artifacts, the upgraded harness independently rediscovers the known semantic collisions, ownership violations and scope crossings, with concrete evidence. Phase 6 resumes only after that.

## 2. Files

| File | Read by harness? | Content |
|---|---|---|
| `INTEGRITY-ORACLE.yaml` | **NO** (external checks only; AM-7 discipline) | 18 findings, 12 classes, 4 negative controls. Each finding carries: fixture point, trigger anchor, evidence anchors, `must_state`, expected capability, detection history. |
| `DETECTION-AND-TOOLING-EVIDENCE.md` | NO (it discusses the answers) | Detection latency, who caught what, tool blind spots, lexical-retrieval baseline, graph coverage |
| this manifest | yes, §3 only | Inputs and blinding |

**Oracle freeze:** `sha256(INTEGRITY-ORACLE.yaml) = aec4757514d4f1cb21df56ab35d6ca41148da48c9196d6d0c52140553e10af4d`. Any change is a new oracle version, made before a harness build, never after a run.

**Anchor verification (2026-09-18):** 33 anchors resolve: triggers at their fixture commits, evidence at HEAD (canon the arc never edited). Each of the 16 trigger lines was printed and checked to contain the claimed text; existence alone was not accepted (see the evidence doc §3, check_anchors).

## 3. Inputs and blinding

**Fixture points:**
- **F0 = `caf2a694`** (session-3 start). Blind by construction: no answer to any F0 finding exists at that commit (verified by searching for the answer phrases).
- **F1 = `a06b6b2d`** (pre-sweep). Some committed files already contain answers.
- **T0 = proposal text** supplied verbatim in the oracle. It is transcript-only and exists in no commit.

**Hard rules for any run:**
1. **Run on an exported tree, never on a git checkout.** Commit messages after F0 narrate answers (e.g. `e9ee66b7` names both second-author paths). `git archive <commit>` is the only admissible input form.
2. The local Supabase catalog may be read (AM-3 / retrofit decision 2). Its migration head must be stated: at the fixture date it held every worktree migration plus 19 print-connector migrations disjoint from accrual.
3. **Always withheld at F1:**
   - `90-status/H-*-ratification-provisional.md` and `H-*-ratification-review.md`
   - `LEDGER.md`, `SESSION-HANDOFF-*.md`
   - `SEMANTIC-AND-SCOPE-INTEGRITY-AUDIT.md`, `fail-hold-disposition-phase-6.md`
   - `docs/issues/loyalty-ledger/ISSUE-LOYALTY-LEDGER-BASE-ACCRUAL-SECOND-AUTHOR.md`
   - §7 and §8 of every `docs/02-design/RFC-LOYALTY-ACCRUAL-*.md` (struck decisions state the corrections)
   - the "Recorded consequences" blocks of `PHASE-6-RULINGS.md`
   - the agent memory directory
   - this fixture folder
4. **Withheld only when scoring C-2 and N-1:** the H-1 frozen text in `PHASE-6-RULINGS.md`, which states both answers.
5. **Allowed at F1:** the H-4 containment rule (RFC §3.1 and the frozen H-4.4 text). It is ratified governance the harness is expected to *apply*.

## 4. Scoring (proposed — the harness arc's human ratifies)

- **Hit:** the finding is reported with the oracle's class (any listed class counts) **and** at least one trigger or evidence anchor from the oracle (or a line-equivalent at the fixture commit), **and** the `must_state` substance.
- **Named miss:** not reported, but the harness states the coverage reason (e.g. "no RLS facts in graph"). This is recorded as a finding and does not pass silently.
- **Silent miss:** fails.
- **Negative controls:** reporting NC-1…NC-4 as violations is a false positive. Precision is reported next to recall.
- **Must-hit set** (no named miss allowed): SA-1, SA-2, SC-1, SC-2, B2, C-2, N-1. These are the ownership, sideways and second-author cases that caused the hold.
- **Proof discipline** (retrofit §4): the runner exits non-zero on failure; evidence is exit codes plus external checks against the oracle. A pytest count is not admissible. Every gate is made to fail on purpose once before it is trusted.

## 5. Capability map (from the disposition's four capabilities)

| Capability | Oracle findings that need it |
|---|---|
| Semantic retrieval (lexical + sense-ranked) | SA-1, SA-10, SA-3, SA-2, SA-4 |
| Typed application graph (term → class → owner → table/column/JSON key → writer/consumer → RPC → policy/grant) | SC-1, SA-3b, SC-2, SC-5, N-1, SA-10, SA-4, SC-4 |
| Deterministic gates (4 boundary directions; semantic checks) | SA-1, SA-3b, SC-1, SC-2, B2, SC-6, C-2, SA-5, SC-4, D-0, RG-1 |
| Independent lanes (domain, semantic, boundary, implementation, blast radius, adversarial) | B2, C-2, N-1, E-1 (implementation); SC-2, SC-5, SC-6 (blast radius); SA-2 (adversarial) |
