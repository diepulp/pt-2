---
artifact: empirical evidence (installment 1) for the harness upgrade — NOT readable by a harness under test (discusses answers)
companion: INTEGRITY-ORACLE.yaml (frozen), FIXTURE-MANIFEST.md
date: 2026-09-18
---

# Detection and Tooling Evidence: Loyalty Phase 6

All counts are computed from `INTEGRITY-ORACLE.yaml` or measured on 2026-09-18. None is recalled.

## 1. Detection latency: "discovered too late", measured

| Measure | Value |
|---|---|
| Findings | 18, plus 4 negative controls |
| Detected only by the post-alarm integrity audit (the normal per-gate loop missed them) | **12 / 18** |
| Detected after ≥ 1 human freeze had already built on the defect | **11 / 18** |
| Survived ≥ 4 freezes | **7**: SA-1, SA-3, SC-1, SC-2, SC-5, SC-6 (5 each); B2 (4) |
| Defect carried *into a later gate by a freeze* | SC-1: H-2's frozen text committed H-5 to reconcile ADR-019 D2, carrying the ownership transfer forward |
| Detected by the human | D-0 (drift into Visit data), RG-1 (carry-forward never reached H-1), C-2 (ledger row ≠ accrued points; the coordinator then deepened it) |
| Introduced by the coordinator's own correction | SA-2: the B1 amendment introduced "upstream"/"operator"; E-1 was propagated into 5 files |
| Coordinator review accepted a defective wording | SA-4: "Loyalty alone **determines** eligibility" was ACCEPTED at the H-2 review |

**Reading.** The per-gate review loop (RFC → provisional → review → freeze) is good at *local* defects, the ones a review can see in the text under review: A1, A2, R2, B1, B2, N-1. It fails at *global* defects, where the counter-evidence sits in canon or in another context: SA-1, SC-1, SC-2. That is the disposition's failure class 1, now quantified.

## 2. Independent reviews that looked and did not see

| Prior independent pass | What it had in view | Near-miss |
|---|---|---|
| H-6 financial-model check (separate agent, `docs/00-vision/loyalty-canonization/40-deliverables/expert-advisories/H6-FACT-CLASS-CHECK.md`) | Cites ADR-054 11 times; analyses "settled theo" as a cross-context fact (`:29`) | Never flags that ADR-054 names "presents it as settled" a defect. **SA-1 was in its direct field of view.** |
| Phase 4 adversarial review (`docs/00-vision/loyalty-canonization/40-deliverables/ADVERSARIAL-ARCHITECTURE-REVIEW.md:39`, P1-1) | `house_edge`/`decisions_per_hour` inside the loyalty pin; "bars Loyalty from reading `game_settings`" | Framed as an ADR-019 conflict. It never resolves `game_settings` → CasinoService. **SC-1 was one edge away.** |

**Reading.** Independence alone did not help: both lanes shared the coordinator's framing. The disposition's lane topology needs **mandates**, not just more agents. A semantic lane with the explicit question "is this term governed elsewhere?" and a boundary lane with an owner lookup would each have caught one of these.

## 3. Tool blind spots (observed on this arc)

| Tool | What it did | What it could not see | Finding it missed |
|---|---|---|---|
| `check_anchors.py --strict` | Every artifact passed (0 broken) | Only that `path:line` exists, never that the line says what is claimed. E-1's wrong count, and every collision, passed it. | E-1, all SA/SC |
| `plpgsql_check` (rolled-back txn) | Function → table/function use | Read vs write (LH-12); copy-paste formulas (the modal BFF formula was found only by body search); **RLS policies, grants, SECURITY INVOKER/DEFINER**, which carried N-1 and SC-3 | N-1, SC-3 |
| Body-regex search | Found writers and inline formulas | Noisy (the `pause` regex matched any mention); no semantics | C-2 (it counted table writers, not meaning authors) |
| `scripts/semantic/srl_intake_lint.py` | — | Hard-codes TIA phrases only (`:27`); by design it cannot detect a *new* term colliding with *other* canon | SA-1, SA-3, SA-4, SA-5 |
| Organism graph (`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml:94`) | Has table-level `owned_stores` (CasinoService → `game_settings`) | No column or JSON-key lineage (`policy_snapshot.loyalty.house_edge` → `game_settings.house_edge`); no RLS/grant/security-mode facts; no term → governing-canon edges | SC-1 (table edge present, lineage absent), N-1, SA-1 |
| GitNexus | Stale index (`6b8d937`); a PreToolUse hook injected loosely matched docs on almost every call | Not consulted for SQL; its injections were noise ("the settled ledger is immutable") | — |
| Human freeze loop (AskUserQuestion) | The most reliable catch point | Catches what the human happens to question | caught D-0, RG-1, C-2 |

## 4. Lexical retrieval baseline (would plain grep over canon have warned before drafting?)

Canon = `docs/80-adrs`, `docs/20-architecture`, `docs/30-security`, and the financial-standard folder, excluding this arc.

| Term | Canon files | Hits | Reviewable by hand? |
|---|---|---|---|
| settle(d/ment) | 48 | 81 | yes, and it would have surfaced ADR-053/054/058 |
| rated play | 10 | 13 | yes |
| upstream | 20 | 34 | yes |
| abandon | 4 | 10 | yes |
| eligib | 40 | 198 | marginal |
| disposition | 30 | 91 | marginal |
| promotion | 49 | 176 | no |
| projection | 114 | 1,025 | **no** |
| complete | 173 | 893 | **no** |

**Reading.** Recall is not the problem: every collision is lexically present in canon. **Precision is.** For narrow terms (settled, rated play), a pre-draft grep would have sufficed and was simply never run. For broad terms (projection, complete), raw matches are unusable. The retrieval layer must rank by **where a term is governed** (decision clauses, SRL class registry, SRM invariants), not by match count. That argues for typed "governs" edges first, with embeddings as a supplement for synonym and sense clustering, not as the primary mechanism.

## 5. Requirements this evidence supports (for the retrofit FIB; not decisions)

1. **Observed plane gains security facts:** RLS policies (command, `WITH CHECK` predicate), table grants, function security mode. Without these, N-1 and SC-3 are invisible (retrofit A1 ontology).
2. **Column and JSON-key lineage:** from a pin key to its source column to the owning table. This is the edge SC-1 needed.
3. **A term → governing-clause index**, built from ADR decision sections, the SRL class registry and SRM invariants, run *before* drafting. This covers SA-1, SA-3, SA-4 and SA-10.
4. **Writer classification by meaning, not table:** `writes(table)` ≠ `authors(meaning)`, e.g. `base_accrual` rows vs all ledger inserts. This covers C-2 and E-1.
5. **Content-checking anchors:** an anchor must bind a claim to a line *and* a predicate over its text. Existence-only checking passed E-1.
6. **Mandated lanes:** each lane gets a fixed question (semantic: governed elsewhere? boundary: owner and direction? implementation: live writers and readers? blast radius: siblings and consumers?). Evidence §2 shows unmandated independence did not help.
7. **Four-direction boundary gate:** upstream, sideways, downstream, ownership. H-4.4 guarded upstream only; SC-2, SC-5 and SC-6 went through the unguarded directions.

## 6. Open: next installments

- Run the retrofit plan's AM-7 accrual oracle and this integrity oracle together once the harness has an observed plane. They are complementary: AM-7 tests *implementation* rediscovery; this tests *governance-integrity* rediscovery.
- Add findings from any resumed gate only as a new oracle version, frozen before the harness build.
