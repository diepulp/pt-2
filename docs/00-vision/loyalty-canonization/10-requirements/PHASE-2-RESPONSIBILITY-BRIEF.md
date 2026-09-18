# Phase 2 — Responsibility Model Brief (expert advisories + derivation)

**Authority:** FIB §4 (fixed terms), §5 (hypothesis to falsify), §6 (evidence classes), §7.4 (experts advise, never ratify), §10 (responsibility derivation), §11 (complexity reduction test), §14 Phase 2, §18 (stop conditions).
**Inputs (all under `../30-references/`):** `GOVERNED-INTENT-RECORD.md`, `ADR-DECISION-INVENTORY.md`, `recon/*.md`, `CURRENT-STATE-ARCHITECTURE-MAP.md`, `COMPLEXITY-DUPLICATION-REGISTER.md`. Read the Phase 1 brief's rules 1, 3, 5, 9, 10 — they still bind (read-only repo, anchors, shell safety, size, honesty).

## Step A — three expert advisories in parallel (write to `../40-deliverables/expert-advisories/`)

Each advisory is **advice** (FIB §7.4). It may say "the owner of meaning M should be responsibility R" as an expert opinion with evidence, but it must label every such sentence `ADVICE:` and must never phrase it as a ruling. It must not select an implementation site. Output format: frontmatter (`arc`, `phase: 2`, `advisory`, `skill`, `date`, `status: advisory — not governance truth (FIB §7.4)`), 5-line summary, body, `## Stop-condition / hard-gate sightings`, `## Questions the responsibility model must answer`.

| Advisory | Skill to load | File | Focus |
|---|---|---|---|
| authority & duplication | `split-brain-authority` | `SPLIT-BRAIN-ADVISORY.md` | classify every entry of the duplication register (fracture type, severity S0–S5); for every **material meaning** (theo-as-accrual-basis, open-slip estimate, points, accrued fact, balance, liability, provenance) lay out the evidenced authority-responsibility candidates WITHOUT selecting; match cure patterns (single-formula-owner, transactional outbox, SRL semantic root); flag any case of FIB §18 "two genuinely different meanings sharing one label" with evidence; SIGP disposition per fracture |
| ledger, fact-class, propagation | `financial-model-authority` | `FINANCIAL-MODEL-ADVISORY.md` | is an accrued-loyalty fact a financial fact under ADR-052's dual-layer model (and is liability valuation inside or outside FIB §4.4)? what ADR-053 scope boundary, ADR-054 propagation-surface contract and ADR-056 relay posture OBLIGATE for a loyalty durable fact and its propagation; where loyalty currently violates or bypasses them; whether any Phase 2/3 option would require changing a financial-system boundary (FIB §8.3 item 4 / §18) — say so explicitly |
| canon propagation & precedent | `system-canon-propagation-authority` | `CANON-PROPAGATION-ADVISORY.md` | which proven exemplars (Table Inventory Accounting SRL-TIA-001 / ADR-059–061, transactional outbox Wave 2, financial value surface) supply patterns Loyalty accrual should conform to and which do not apply; register/map classification of the loyalty nodes and edges; whether the pre-harness canonization strategy's target model (§3) is consistent with the Phase 1 evidence or superseded by it; what "propagated" (vs merely implemented) would mean for the accrual fact |

Each advisory must verify every factual claim its skill makes against the worktree before writing it (authority skills have carried stale claims before).

## Step B — derive the responsibility model (one agent; write `../40-deliverables/RESPONSIBILITY-MODEL.md`)

Consume everything above. Derive — **do not assume** — the answers to FIB §10, in this order, each with the evidence that forces it:

1. **RatingSlip / measurement responsibility** — what meanings must become stable when a RatingSlip changes state? (name the meanings, not the columns)
2. **Loyalty responsibility** — what inputs should Loyalty legitimately receive? what meaning does Loyalty itself own?
3. **Ledger responsibility** — what fact becomes durable and immutable? keyed by what identity? when?
4. **Propagation responsibility** — what representation legitimately communicates accrued loyalty downstream, and what is merely a projection or presentation?
5. **Consumer responsibilities** — per consumer class (FIB §10: raw measurement / theo / points / balance / provenance / presentation-ready), which consumers need which, with the rule "a consumer MUST NOT receive lower-level inputs merely because they make local recomputation convenient" applied to each current consumer in the matrix.
6. **Legitimate cross-context facts** — the exact facts that may cross measurement → Loyalty and Loyalty → consumers; for each: is it one fact or two under one label? does `theo` qualify as a measurement fact (FIB §4.5 — this is a question, not an assumption)?
7. **Test the §5 hypothesis** — state where the evidence falsifies, simplifies, or refines it; do not decorate it with implementation names.
8. **§11 Complexity Reduction Test** answered for every meaning/representation the model retains.
9. **Mapping table** (last, and clearly labelled Class B ↔ Class C): responsibility → current surfaces that today perform it (from the recon), with the FIB §9 provisional class of each. This is the ONLY place implementation names appear.

Iterate internally until the model is coherent (no meaning with two owners; no consumer without a named authoritative source; no fact crossing a boundary without a named producer). Record iterations you discarded and why under `## Discarded framings`. Frontmatter status: `working-evidence (FIB §8.1) — Class C, provisional until Phase 6`. End with `## Stop-condition / hard-gate sightings` and `## Open questions carried to Phase 3`.
