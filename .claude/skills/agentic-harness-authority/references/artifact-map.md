# Authority Chain & Artifact Map

Use this to point any session at the right authoritative file — and away from the stale ones.

## Authority chain (higher wins on conflict — README §"Authority chain")

**Base arc:**
```
0. FIB-constitutional-graph-steward            ROOT SCOPE (in/out, ruling shape, §16 gate)
1. ORG-GRAPH-PHASE-LEDGER-001                  SEQUENCING (phase gates; "v0" = Phases 0–4)
2. PRD-H-constitutional-graph-steward-v0       REQUIREMENTS & ACCEPTANCE
   + PRD-H-P4-steward-ruling-skill-v0          Phase-4 requirements (delivered; gate-passed 2026-07-09)
3. static-dynamic-graph-directive (§4.4)       the steward_ruling SHAPE + static/dynamic model
4. ORG-GRAPH-P3/P4 plans + briefs              per-phase execution detail
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1      the frozen ID join-key namespace (sole ID authority)
   ── ARC + RESEARCH are NON-authoritative (compass only)
```

**Governance retrofit (EXEC-094) — its own chain, entered through base-arc §16:**
```
0. FIB-org-graph-governance-retrofit           ROOT SCOPE (ratified 2026-08-12; §13 expansion gate)
1. ADR-064  ruling-schema re-freeze            the contract change (v0.0 -> v0.1.0)
   ADR-065  observed-vs-ratified firewall      observation_status ⟂ authority_status
2. SEC-NOTE-ORG-GRAPH-RETROFIT                 controls C2/C5/C6/C8/C9 + Disposition Amendment 1
3. PRD-094 -> EXEC-094-...-PATCHED             requirements -> execution (COMPLETE 2026-08-13)
4. ORG-GRAPH-REFREEZE-RATIFICATION-RECORD      the WS3 constitutional act
```
Exact paths (verified on disk 2026-08-13):
- `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md` — note the filename is *governance*-ruling-schema, not steward-ruling-schema
- `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md`
- `docs/30-security/SEC-NOTE-ORG-GRAPH-RETROFIT.md` → `#disposition-amendment-1` for the C8 deferral
- `…/00-authority/FIB-org-graph-governance-retrofit.md` → **§13** = "Deferred future capabilities (this retrofit's expansion gate)"

Oracles for the governance proof: `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 (ratified 2026-08-12, **observation-scoped** — it ratifies findings, never an authority site) + `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5.

## Folder map — root `docs/00-vision/agentic-loop/agentic-harness/`

| Folder / file | Role |
|---|---|
| `00-authority/` | FIB, static/dynamic directive, constitution-drafting directive, **phase ledger** |
| `10-requirements/` | PRD-H (main), PRD-H-P2 (sidecar), **PRD-H-P4 (delivered — gate-passed)** |
| `20-plans-briefs/` | P3 traversal-engine plan (executed), **P4 steward-ruling brief** (executed; field→query wiring), `constitutional-change-path-direction.md` (mutation-path seed, §16) |
| `30-reference/` | ⚠ **NON-authoritative:** ARC (stale slugs/scope), RESEARCH (industry compass), the skill-creation brief |
| `40-deliverables/` | **SOURCE OF TRUTH** — see below |
| `90-status/` | PRECIS-0-3, phase-4 scaffold directive, ruling-shape reconciliation handoff, DA findings |

**`40-deliverables/` (source of truth):**
`D3LT-ORGANISM-CONSTITUTION-v0.md`, `D3LT-ORGANISM-GRAPH-v0.yaml` (now carries the `e3` `governance_binding`), `organism.schema.json` (amended for it), `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md`, **`STEWARD-RULING-SCHEMA-v0.yaml` (live, v0.1.0)**, `archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml` (the superseded contract the base-arc examples conform to), `candidate/` (WS2 pre-ratification staging), and three example rulings:

| `examples/…` | contract |
|---|---|
| `steward-ruling-loyalty-accrual-v0.yaml` | archived v0.0 — base-arc golden |
| `steward-ruling-loyalty-accrual-final-v0.yaml` | archived v0.0 — base-arc accepted ruling (`admit_with_containment`) |
| `steward-ruling-loyalty-accrual-governance-v0.yaml` | **live v0.1.0** — EXEC-094 governance ruling, route `ADR` |

## Other key pointers

- **Scaffold (intent frozen):** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
- **Tooling:** `tools/organism-graph/` —
  - base arc: `load_graph.py`, `queries.py` (**unchanged by EXEC-094** — DEC-094-4), `validate_graph.py`, `run_golden.py`, `golden_questions.yaml` (now 12 questions), `negative-test.yaml`, `steward_report.py` (mechanical-tier CLI, now emits the governance tier), `test_steward_report.py` (**7/7**)
  - EXEC-094: **`validate_governance.py`** (the C5 *named owner* of all governance validation — one rule, one owner), **`test_governance_binding.py`** (**8/8**), **`fixtures/`** (`state1/`, `state4/`, `negative/` — 5 negative fixtures each rejected for its *own* reason within `max_errors: 1`), **`check_constitutional_change_control.py`** (C8 state-as-found, re-runnable)
- **Governance status records:** `90-status/` — `C8-org-graph-change-control-verification.md`, `PRD-094-ratification-state-verification.md`, `PRD-094-reconciliation-record.md` (WS7 AC-5), `PRD-094-efficacy-review.md` (**WS8 terminal, signed**)
- **Proof oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Skill format:** `.claude/skills/agent-skill-spec.md`
- **Structural exemplars:** `.claude/skills/split-brain-authority/`, `.claude/skills/system-canon-propagation-authority/`

## Current arc state (2026-08-13 — verify against the ledger and the PRD-094 checkpoint)

**Base arc.** Phases 0–3 gate-passed 2026-07-07; engine live and read-only proven. **Phase 4 gate-passed 2026-07-09** on human terminal-proof acceptance (4/4 predicates vs `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`). Ruling shape frozen `09cf561f`; PRD-H-P4 at v0.3 (D1 = Option-A; DEC-BUILD-1 = `direct_graph_evidence` in comment form). Arc **ENDED**; FIB §16 opened. Committed `2104e834`.

**Governance retrofit (PRD-094 / EXEC-094).** The first — and so far only — program admitted through §16. **COMPLETE 2026-08-13**: 9 workstreams (WS0–WS8), 9 gates, four of them human acts (WS0 preconditions · WS3 contract re-freeze · WS7 artifact review · WS8 terminal efficacy). Committed `dfb37abb → 0fcabfde` on `feat/org-graph` (11 commits, +9,084). Checkpoint: `.claude/skills/build-pipeline/checkpoints/PRD-094.json` (`status: COMPLETE`).

Delivered: the `e3` `governance_binding`; contract re-frozen **v0.1.0** (20 → 31 required fields); `validate_governance.py` as the C5 named owner; five-state fixtures with 9 mutation probes proving every check bites; the governance ruling; ADR-064 + ADR-065 ratified.

Terminal outcome, deliberately: the fracture is left **undecided and honestly labeled** — `authority_status: contested`, `authoritative_site: null`, routed to a human, two competing sites recorded and neither ranked. **Both arcs have ENDED.** The live gate is now the governance FIB **§13**; C8 stays deferred-on-record and configuring it is an anti-requirement.
