# PRD Review Protocol (Phase 5)

One adversarial pass over the PRD before the `prd-approved` gate. One reviewer, one verdict, and the human decides on a BLOCK.

## 1. Staleness check

Compare the last change to each Phase 0–4 artifact (and the FIB pair, when bound) with the PRD. If any of them changed after the PRD was written, reconcile the PRD with it before the review.

## 2. Dispatch

```
Skill(skill="devils-advocate", args="Review PRD {prd_path} against {boundary_path}, {scaffold_path}, {rfc_path}, {sec_note_path}, {adr_paths}. Apply the attack angles in .claude/skills/feature-pipeline/references/prd-review-protocol.md.")
```

The `devils-advocate` skill owns the method, severity rubric and output format.

## 3. Attack angles

**Scope and security**
- A PRD acceptance criterion that violates a scaffold non-goal. Cite both lines.
- A SEC note control with no matching acceptance criterion.
- PII or financial data handling that contradicts the SEC note.
- A deferred risk that the PRD silently un-defers.

**Testability and architecture**
- An acceptance criterion that no test could prove (P1).
- A criterion that contradicts a referenced ADR, or an `adr_refs` ID that does not exist.
- A write to a table owned by another bounded context, checked against the SRM.
- A new UI surface without the Surface Classification fields (ADR-041).
- A metric with two different formulas, or none, so that a developer would have to guess.

**Coherence across artifacts**
- A break in the decision thread: scaffold, then RFC, then ADR, then PRD.
- A criterion that depends on behavior no artifact specifies (errors, edge cases, concurrency).
- Performance, observability or migration concerns raised in the RFC with no criterion in the PRD.
- An overview, problem statement or goals table that promises more than the body specifies (P1).

## 4. Reviewers may not amend ADR requirements

If the PRD contradicts an ADR, the finding is: "PRD contradicts ADR-{ID} §{section}: {requirement} required but absent." The remedy is to restore the requirement or amend the ADR, and the human chooses which. A patch may suggest an implementation approach but must not reduce, downgrade or waive a requirement.

## 5. Gate logic

| Verdict | Result |
|---------|--------|
| Ship | PASS |
| Ship w/ gates (no P0) | WARN: present the findings, human decides |
| Do not ship (any P0) | BLOCK: human chooses revise, override with a recorded reason, or abort |

There is no automatic retry.

## 6. Checkpoint

Record `ran`, `verdict`, `p0_count`, `p1_count`, `attempt` and `override_reason` in `da_review`. Leave the `magnitude_*`, `tier_*`, `team_*` and conflict fields at their defaults; they remain in schema v8 for older checkpoints.
