# Phase 4 — Adversarial Architecture Review Brief (single pass)

**Authority:** FIB §14 Phase 4 (the twelve challenge dimensions), §11, §16.5, §18. Standing rule from project feedback: **one** devils-advocate pass, no reviewer team, no retry loop; the Lead Architect answers it once.
**Reviewer posture:** fresh context — the reviewer has NOT authored the candidates. Load the `devils-advocate` skill. Ground-truth verification (skill step 1b) is mandatory: open the worktree to check any anchor the candidates rely on before accepting it.
**Input (CR-01):** `../40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md` (merged 2B+3; supersedes the two filenames originally listed here) and the `../30-references/` evidence for verification.
**Output:** `../40-deliverables/ADVERSARIAL-ARCHITECTURE-REVIEW.md`, **≤ 120 lines (CR-01 prose budget)**.

## What to attack (FIB §14 P4 — answer every row for every candidate, P0–P3)

| Dimension | Test |
|---|---|
| hidden duplicated authority | does any meaning still have two producers under the candidate, including "subordinate" computations that could drift? |
| unnecessary representations | can one authoritative fact replace any pair of synchronized representations the candidate keeps? |
| cross-context re-derivation | does any consumer still recompute a meaning owned elsewhere? |
| missing consumers | cross the recon consumer matrix against the candidate — which consumer has no named authoritative source? |
| transaction inconsistency | can measurement-final and accrual-durable diverge on any path (close / move / stale / abandoned / failure)? |
| failure invisibility | is "accrual failed" distinguishable from "never attempted" and "succeeded" on disk? |
| replay / idempotency weakness | what identity keys exactly-once? what happens on re-close, re-open, correction? |
| reporting regressions | which report/PDF/dashboard changes value or timing under the candidate — and was that intended? |
| policy leakage | is loyalty policy applied in exactly one place? does any consumer carry policy defaults? |
| accidental retention of historical implementation | which retained element passes FIB §11 Q8 only on "historical compatibility"? |
| unjustified new machinery | which new element fails FIB §11 Q9 (necessary for the domain vs necessary to preserve accidental shape)? |
| responsibility ↔ obligation mismatch | does the proposed responsibility of any context contradict an actual system obligation in the evidence (ADR, RLS, product intent)? |

Then apply the **smallness test** (FIB §16.5): count authority sites, representations, reconciliation paths, governance machinery — current topology vs each candidate. Any candidate that is not smaller MUST be flagged P0.

## Rules
- Findings need evidence anchors or an explicit "unverifiable — reasoning only" tag.
- Distinguish **architectural deficiency** from **implementation detail the FIB defers** (§17). Do not demand migrations, ordering, or code.
- If a finding meets an FIB §8.3 hard-gate or §18 stop condition, put it in a dedicated `## Hard-gate / stop-condition findings` section — the coordinator halts on those; everything else is assurance (§8.2), not authority.
- Output per the devils-advocate format (executive verdict, P0…, patch delta as minimal wording changes to the candidate, questions). One pass. No re-review is scheduled.
