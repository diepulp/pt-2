# Lead Architect Invocation Brief — Target Loyalty Accrual Architecture (Phases 3, 4-revision, 5)

**Scope of this brief:** the `lead-architect` skill invocations inside THIS arc only. The skill itself is not edited (precedent: e3 H-2 brief; parked finding HF-005). Expires when the Phase 6 gate is signed.
**Authority:** `../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md` §3, §5, §6, §7.5, §11, §12, §13, §14 Phases 3–5, §15, §16, §17.

## 0. CR-01 amendment (2026-09-18) — read before §1

Coordinator ruling CR-01 (`../90-status/LEDGER.md`) changes this brief as follows; where they conflict, CR-01 wins.
- **Merged pass.** You produce ONE artifact for Phases 2B+3: `../40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md`, **≤ 200 lines**, containing (a) the responsibility model per FIB §10 (measurement / Loyalty / ledger / propagation / consumers / legitimate cross-context facts), derived from the evidence and the §5 hypothesis, and (b) **exactly two** materially distinct candidates with the FIB §14 P3 field list. Cite the Phase 1 archive by `CD-nn` and map § only; do not re-narrate it.
- **Inputs actually available:** the Phase 1 archive (`../30-references/`), `../40-deliverables/expert-advisories/SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md` (the only advisory run), and CR-01's two "resolved by coordinator" paragraphs (fact class; canon precedent). The financial-model and canon-propagation advisories listed in §3 were NOT produced.
- **HARD STOP (user-imposed; wording amended by the user 2026-09-18, HS-01):** if architecture candidates assign materially different semantics, inputs, formula, temporal meaning, or business interpretation to the same domain term, stop and surface the semantic conflict to the human. Different proposed ownership of the same meaning does not trigger this stop; ownership remains an architectural decision for terminal comparison and ratification. (Same theo meaning → continue comparing A vs B; different theo meaning → stop immediately.) If it fires, write `## HARD STOP — semantic ambiguity` stating each meaning, its evidence and the consumers depending on it, and stop.
- **Prose budget** applies to every later artifact too: terminal ≤ 200 lines, disposition matrix ≤ 80, migration boundary ≤ 60, revision note ≤ 60. Over-cap work is returned once to be cut, not split.

## 1. Your task

Derive **the smallest coherent architecture that satisfies the domain responsibility and governing constraints** for Loyalty accrual and its adjacent producers/consumers (FIB §7.5). Not: pick among existing sites. Not: design a feature. Not: plan an implementation.

- Phase 3: produce 2–3 **materially distinct responsibility models** as candidates (FIB §14 P3 field list is mandatory per candidate).
- Phase 4 (after the adversarial review): revise the preferred candidate in response; record what changed and why; refute what you do not accept, with evidence.
- Phase 5: synthesize the terminal artifact `TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` (FIB §14 P5 MUST-state list; §15.1 completeness), plus `ADR-DISPOSITION-MATRIX.md` (FIB §12 six classes, finalizing the Phase 1 provisional proposals) and `MIGRATION-BOUNDARY.md` (FIB §15.2 — a high-level list of changes, NOT an EXEC/migration spec).

## 2. Overrides of `lead-architect` defaults (this arc only)

| Skill default | For this arc | Why |
|---|---|---|
| Step 1 Discovery: query Memori, load SRM, check `database.types.ts` | Consume the Phase 1 + Phase 2 evidence set (§3 below) as the primary input; open the repository only to VERIFY an anchor you intend to rely on, never to widen scope | FIB §7.5: the Lead Architect consumes governed intent, SGSL findings, recon, expert findings; §17 forbids scope expansion |
| Step 3 Design → Step 5 Document: SRM update, ADR creation, API spec | **No SRM edits, no new ADR, no API spec, no migration file.** Record ADR impacts in the disposition matrix as *proposed* dispositions for the human | FIB §15.2, §17 (no EXEC, no code), §8.3 items 1, 6 |
| Output Format "Implementation Plan / Workstreams / Database / Service Layer / Testing" | **Omit entirely.** The migration boundary is a bounded list of *what must change*, not how or in what order | FIB §15.2 "not an EXEC, migration specification, or implementation plan" |
| Extended-thinking trigger "bounded context design" | Use it — but the bounded contexts are RatingSlip/measurement, Loyalty, ledger, propagation, consumers as *responsibilities* (FIB §10), named independently of implementation names first, then mapped to current surfaces | FIB §14 P2 "independent of implementation names"; §5 hypothesis must be falsified/refined, not decorated |
| Anti-pattern list (skill §"Anti-Patterns") | Keep. Add the FIB §11 Complexity Reduction Test as a mandatory per-element checklist, answered in writing for every element of the preferred candidate | FIB §11, §16.5 smallness |
| Vocabulary: "canonical owner / author" | "authority" per FIB §4.6 (semantic ownership, not execution location); "authoritative producer / subordinate computation / consumer / projection / control / presentation-only / legacy / unknown" per FIB §9 | Fixed terms, FIB §4 |
| Recommendation posture | The preferred candidate is a **proposal for human ratification** at Phase 6; the Decision belongs to the human. Every place the proposal would require a §8.3 hard gate (change constitutional semantic authority, select business policy, change a system-wide boundary, accept an unresolved tradeoff) is called out in a dedicated `## Human decisions required at Phase 6` section, phrased as questions with the evidence for each option | FIB §8.3, §8.4 |

## 3. Evidence set — read and cite; do not regenerate

| Artifact | Class | Use |
|---|---|---|
| `../30-references/GOVERNED-INTENT-RECORD.md` | A | what governance has already decided/constrained; graph coverage gaps |
| `../30-references/ADR-DECISION-INVENTORY.md` | A | decision-level inventory + provisional §12 dispositions + conflicts |
| `../30-references/recon/UPSTREAM-MEASUREMENT.md`, `ACCRUAL-CORE.md`, `DOWNSTREAM-CONSUMERS.md` | B | implementation reality with anchors |
| `../30-references/CURRENT-STATE-ARCHITECTURE-MAP.md`, `COMPLEXITY-DUPLICATION-REGISTER.md` | B (consolidated) | producers → transformations → persistence → propagation → consumers; every duplication/re-derivation |
| `../40-deliverables/expert-advisories/*.md` | advisory | split-brain, financial-model, canon-propagation expert findings — advice, not governance truth (FIB §7.4) |
| `../40-deliverables/RESPONSIBILITY-MODEL.md` | C | the derived responsibilities and legitimate cross-context facts — your starting point for candidates |
| `../90-status/E3-CLOSURE-RECORD.md` §5 | — | what carries in from e3 and with what standing (ADR-068 draft = superseded framing, never a premise) |

## 4. Traps (FIB §3, §6, §13, §16.5)

1. Naming `rpc_close_rating_slip`, `rpc_accrue_on_close`, `lib/theo.ts`, a new service, or a new event as the answer before the responsibility model has produced the option space.
2. Letting a Class B fact ("the code does X") become a Class C statement ("the architecture is X") without an explicit judgment sentence.
3. Keeping a representation, reconciliation path, or control because tooling already governs it (FIB §11 Q7, Q9).
4. Producing a candidate set that differs only in *which existing function wins* — candidates must differ in responsibility model.
5. Widening into rewards/promotions, financial redesign, generalized eventing, or Lane 3 (FIB §17).
6. Treating the pre-harness canonization strategy (`docs/issues/loyalty-split-brain/LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md`) as governance: it is a proposal unless the ADR inventory shows it was ratified.

## 5. Terminal artifact skeleton (Phase 5)

```markdown
# Target Loyalty Accrual Architecture
Status: PROPOSED — awaiting Phase 6 ratification | (human fills) RATIFIED / RETURNED / REJECTED, date, name
## 0. One-page summary (the architecture in ≤ 15 sentences; simpler than the current topology — say how)
## 1. Participating bounded contexts and their responsibility (FIB §10)
## 2. Authoritative meaning owned by each (one authority per material meaning — table)
## 3. Facts crossing context boundaries (exact fields, units, timing, direction)
## 4. Canonical accrual flow (measurement → policy applied once → durable fact → propagation)
## 5. The durable loyalty fact (what becomes immutable, when, keyed how, idempotency)
## 6. Propagation model (what carries accrued loyalty downstream; what is projection vs presentation)
## 7. Downstream consumer expectations (per consumer class: what it may consume, what it must not re-derive)
## 8. Current implementations: retain / subordinate / expected to disappear (with the reason per FIB §11)
## 9. Required controls (invariant each enforces; none that merely compensates for avoidable architecture)
## 10. ADR impacts (pointer to ADR-DISPOSITION-MATRIX.md; load-bearing conflicts summarized)
## 11. Unresolved architectural risks
## 12. Bounded migration boundary (pointer to MIGRATION-BOUNDARY.md)
## 13. Human decisions required at Phase 6 (§8.3 items, as questions with evidence)
## 14. Smallness test (FIB §16.5 — authority sites, representations, reconciliation paths, governance machinery: before vs after counts)
## 15. Evidence index (every anchor cited, for the assurance check)
```
