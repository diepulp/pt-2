# SGSL Lane 2 — Coordination Plane / Case Graph — Artifact Index

> **Looking for the bigger picture?** This README indexes the **Lane 2** sub-arc only. Lane 2
> is not an independent program: it is the second lane of the SGSL direction and enters only
> through the SGSL FIB's own expansion gate. For the parent arc see
> [`../README.md`](../README.md); for the two prior arcs the whole line of work consumes
> without amending, see [`../../agentic-harness/README.md`](../../agentic-harness/README.md)
> and [`../../agentic-harness/AGENTIC-HARNESS-TOPOLOGY.md`](../../agentic-harness/AGENTIC-HARNESS-TOPOLOGY.md).

**What this is:** Lane 2 of the three-lane SGSL direction — a **coordination plane**, not an
execution engine. Lane 1 solved *access to governance meaning* (`query_governance` /
`evaluate_seam` / `get_evidence`, assembled into one `SemanticMediationResult`). What remains
is *coordination among capabilities*: one bounded remediation case that holds durable shared
state, activates only the capabilities currently eligible to act, suspends for explicit human
judgment, resumes without reconstructing itself from conversational history, converges into
the existing deterministic build machinery, and reopens **only** the affected reasoning path
when later evidence invalidates a prior conclusion. The first and only authorized exemplar is
Loyalty / RS→Loyalty `e3`. Lane 3 (execution) is named but explicitly **not** built here.

**Folder taxonomy inherited verbatim from `../` (SGSL), which took it from `agentic-harness/`**
(2026-09-02), so a session already oriented in the base / retrofit / SGSL arcs finds the same
shape here: `00-authority` (what you must obey) → `10-requirements` (what to build) →
`20-plans-briefs` (how it executes) → `30-reference` (compass, non-authoritative) →
`40-deliverables` (source of truth, tool-consumed) → `90-status` (where things are). Reusing
the taxonomy is deliberate: it is the same discipline the SGSL FIB enforces at the interface
layer — one shape, cited by reference, never reinvented per-arc or per-lane.

---

## Current state

- **FIB RATIFIED 2026-09-02. The SGSL §13 Lane 2 subsection is OPEN.** Single scope authority:
  `00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` (frozen for downstream design;
  §K governs any change). The two pre-ratification drafts are in `00-authority/archive/`.
- **EXEC-096 `GATE_COMPLETION` cleared** (signed PASS, `55fbcdc8`) — §J item 1 satisfied, so Lane 2
  has a lawful semantic intake via `semantic_mediation(...)`.
- **Next artifact: the ADR (§J item 2), REQUIRED — authored by the feature pipeline, not ahead of
  it.** Then the SEC note (§J 3), the §Q proof oracle (§J 3b, before PRD drafting begins), PRD, EXEC.
- **§Q proof oracle: REQUIRED, undeclared.** Blocks the PRD, not the ADR.
- **Five §L questions are GATING** (2, 3, 5, 7, 11); the ADR closes them.

## The one test this lane's documents are held to

> **Does this artifact prevent a concrete class of implementation error?**
> If yes, keep it. If it merely restates something already frozen elsewhere, defer it or delete it.

Applied 2026-09-02: a ratification record, a reconciliation proposal, a draft ADR section and a
complete ADR-067 were deleted as governance drift — their durable content was already in the FIB.
See `90-status/LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md` § "Second instance, inverted".

---

## Folders

| Folder | Role | Contents |
|---|---|---|
| **00-authority/** | What you MUST obey | the ratified FIB, the coordination-plane direction doc it consolidates (architectural basis — provisional, not authorization), and `archive/` |
| **10-requirements/** | What to build | *(empty — the ADR and PRD are the pipeline's to author)* |
| **20-plans-briefs/** | How it executes | *(empty — awaiting the EXEC-SPEC)* |
| **30-reference/** | ⚠ **NON-AUTHORITATIVE** — compass only | LangGraph OSS evidence packet (current technology direction; **unpinned**), ADK runtime selection (superseded on direction; owns the shared **E3-R1..R8** criteria), **Lane 3 provisional direction** (a Lane 2 *constraint* — **mandatory to apply** per FIB §I.2, non-authoritative as a document), `lane-2-refs.md` |
| **40-deliverables/** | Source of truth, once built | *(empty)* |
| **90-status/** | Where things are | control-plane evidence notes (three verified findings, decides nothing); the two recorded pipeline-drift failures |

---

## Reading order for a new session

```text
1. This README                                          (orient)
2. 00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md
                                                         (THE scope authority: §A0.1 gate
                                                            opening, §J artifact sequence,
                                                            §L GATING questions, §Q oracle,
                                                            §R artifact map)
3. 00-authority/LANE-2-FIB-RATIFICATION-RECORD.md        (what was ratified, what it did NOT
                                                            do, and one disposition assigned
                                                            at reconciliation to correct)
4. 00-authority/AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md
                                                         (the full case-graph architecture the
                                                            FIB compresses — direction, not
                                                            authorization)
5. 30-reference/LANE-3-DIRECTION-PROVISIONAL.md          (where Lane 2 STOPS — read before
                                                            designing convergence; it constrains
                                                            Lane 2, it does not import Lane 3)
   30-reference/LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md  (current technology direction)
   30-reference/LANE-2-ADK-RUNTIME-SELECTION.md          (the E3-R1..R8 criteria both runtimes
                                                            were judged against; superseded on
                                                            direction only)
   30-reference/lane-2-refs.md                            (research reading list)
   ── all of 30-reference/ is rationale ONLY, never a plan
6. 10-requirements/ADR-067-DRAFT-runtime-boundary-section.md
                                                         (what is already frozen about the
                                                            runtime, what is deliberately left
                                                            to PRD/EXEC, and the pipeline's
                                                            entry conditions)
7. 90-status/LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md
                                                         (the process failure this lane is
                                                            explicitly structured to avoid)
   ── do not start 10-requirements/ or 20-plans-briefs/ work until a human ratifies the FIB
      (§L) AND explicitly accepts the embedded-LangGraph-vs-platform distinction (§M)
```
