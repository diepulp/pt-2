# EXEC-096 — Milestone Precis

**SGSL Post-Lane-1 Semantic Mediation Assembler — the consumer boundary**
Closed 2026-09-02 · branch `feat/org-graph` · build commit `62bfaf22` · 3 new files, 1,279 LOC
GATE_COMPLETION signed PASS by the human authority. All 10 of directive §14's criteria are met; the *committed-callable* criterion was satisfied by `62bfaf22`, which lands before the signed record.

---

## What it was

PRD-095 / EXEC-095 shipped Lane 1: three live, typed, callable governance operations — `query_governance(subject)`, `evaluate_seam(seam_id)`, `get_evidence(claim_type, claim_id)` — each parity-proven against the pre-Lane-1 Steward oracles. It also ratified a fourth thing it deliberately did **not** build: `SemanticMediationResult`, the unified envelope a single caller should receive. That type had a schema, a Gate-H9 ratification (twice), and two hand-authored example instances. It had **no live constructor**. PRD-095's own precis named the gap and refused to close it in-arc.

EXEC-096 is the thin build that closes it, and nothing else. The directive frames it as *"deliberately trivial"* — the risk it guards against is not difficulty but drift: an assembler that quietly becomes a second reasoning tier while calling itself integration.

## What shipped

|                          |                                                                                                                       |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| **Workstreams / gates**  | WS0–WS3 + GATE_COMPLETION; gates `containment-baseline`, `script-test` ×2, `test-pass`, `containment-comparison`, `decision-approved` (pending) |
| **New callable**         | `tools/organism-graph/sgsl/assembler.py` (321 LOC) — `semantic_mediation(subject, seam_id=None)`, the sole live constructor of `SemanticMediationResult` anywhere in the package |
| **New infrastructure**   | `tools/organism-graph/load_semantic_mediation_schema.py` (113 LOC) — ratified-schema acquisition adapter (DEC-096-13, added mid-build) |
| **New test suite**       | `tools/organism-graph/test_sgsl_assembler.py` (845 LOC) — 10/10, six proof groups (a)–(f) |
| **Decisions recorded**   | DEC-096-1 … DEC-096-14 (14), six risk entries, six adversarial review rounds pre-dispatch |
| **Standing regression**  | 10/10 assembler · 11/11 parity · 12/12 golden · 7/7 steward-report · 2/2 validate-regression · 8/8 governance-binding · containment diff exit 0 (13/13 files) |
| **Containment footprint**| 3 files added, **0 modified** under `tools/` — mechanically proven, not asserted |

## The capability gained

**Before:** a consumer wanting the governance picture for `e3` had to invoke SGSL's primitives itself, in the right order, and assemble the envelope in its own code — which meant every consumer re-implemented the composition, and each got to decide independently what "the whole picture" meant. The ratified unified contract was a document, not something you could call.

**After:** one call returns one schema-validated envelope.

```text
semantic_mediation("stabilize loyalty accrual")
    -> SemanticMediationResult   (validated against the H9-ratified schema, every return path)
```

Concretely, the harness has gained four things it did not have:

1. **A consumer boundary, not just an interface.** A downstream agent no longer needs to know SGSL's internal primitive call sequence — proven by WS3(d), a consumer-shaped function mechanically closure-guarded (via `__code__.co_names`) against reaching for the Steward prose ruling, the graph, or the primitives. It sees one object and recovers every live `e3` fact the FIB-094 Steward exemplar reported: the authority contest, the permitted SDLC route set, the escalation requirement.

2. **A fail-closed posture that is proven rather than designed.** DEC-096-12 made the negative fixture *mandatory*: a monkeypatch that drives both constituent primitives into `internal_failure` at one patch point, with the resulting envelope asserted schema-conformant. A validation step that runs only on the happy path is not a validation step. On that path the envelope carries `derivation_record: None` rather than minting a fresh `graph_version` the failing call never held — the directive's §7 "never invent the missing fact", made mechanical.

3. **The judgment boundary re-asserted at the envelope, not just the primitives.** `governance_axis` / `admissibility_decision` / `required_sdlc_artifact` / `selected_route_reason` are `None` on every result, unconditionally — no parameter, no lookup, no echo path exists that could populate them. Asserted over a recorded ledger of every call the suite makes, success and fail-closed alike, never as a spot check.

4. **A layering rule the package now enforces on itself** — see below. This was not in the plan; it is the more durable gain.

**Scope of the claim.** v0 is cardinality-1: one curated subject, `e3`. Parity is proven over the *live-derivable* field subset, as the directive's own Addendum (2026-08-31) defines it — the four judgment-tier fields are lawfully null and are not a reproducibility target. This build does not claim SGSL is a generalized governance platform, that the constitutional graph is mutable, that governance can self-correct, that Lane 2 is implemented, that SGSL is exposed over any transport, or that the Steward judgment function has been automated.

## Governance decisions that now stand

- **DEC-096-13 — schema acquisition is infrastructure, not SGSL semantics.** `sgsl/*.py` SHALL perform no direct filesystem I/O; ratified-artifact loading is delegated to a top-level adapter. This mirrors the posture Lane 1 already held implicitly (`service.py` obtains its graph via `load_graph()`, never a path of its own) and that AC-8's import allowlist already ratified. It matters most *before* Lane 2 begins consuming SGSL: a coordination-plane caller must never trigger a semantic call whose implementation reaches into repository paths of its own devising.
- **DEC-096-9 — the envelope mints its own provenance.** `derivation_record.capability_invoked == "semantic_mediation"`, built fresh rather than passed through from either constituent (which would carry `"query_governance"` and silently fail parity against both oracles).
- **DEC-096-8 — `get_evidence` is out of v0 scope entirely.** `evidence` is `query_governance`'s own `traversal_evidence`, verbatim. The ratified schema's own field description forbids inventing evidence that does not already exist upstream; an earlier draft would have contradicted the contract it exists to satisfy.
- **DEC-096-14 — recorded, not fixed.** The ratified schema's `$id` still reads `SEMANTIC-MEDIATION-SCHEMA-v0.candidate`. Correcting a ratified artifact is a governance act, not an EXEC-level repair; surfaced for the human authority instead.

## The defect the build caught in itself

One, and it is the interesting one — because six adversarial review rounds did not find it.

Rounds 1–6 (four self-audits, two external, all recorded in the EXEC-SPEC header) caught real defects: an oracle-file read that made the new contract depend on the artifact it supersedes; a caller-supplied judgment-injection parameter; a false "only four fields differ" premise never re-diffed after revision; a `control_coverage` field **no constituent type actually exposes**; a conditional fail-closed test that could pass without ever running.

The seventh defect surfaced only when the gate suite was **executed** against the built artifact: `test_sgsl_parity.py` AC-5 failed, and the cause was architectural. `sgsl/assembler.py` had become the first `sgsl/*.py` module ever to touch the filesystem. AC-5 had, until that moment, encoded two invariants at once — its stated one (*SGSL performs no writes*) and an accidental but real one (*`sgsl/*` performs no direct filesystem I/O*) — indistinguishable for as long as every module acquired its artifacts through `load_graph()`.

The available quick fix was to swap `.open("r")` for `read_text(`, which AC-5 does not forbid. It was rejected: it would have resolved a latent ambiguity in the weaker direction *by accident*, turned a green gate into false evidence of conformance, and left no trace that a decision had been made at all. The disposition was a boundary correction (DEC-096-13) plus a new guard, WS3(f)(i), that is deliberately **stricter** than AC-5 — and verified non-vacuous by probe: with a `read_text()` call planted inside `sgsl/`, AC-5 reports 11/11 GREEN while (f)(i) trips.

## Where it stops

Hard, and in two places.

**The arc is closed, and closure resolved nothing beyond §14.** Four items are carried forward on the record, none of them fixed by this build: the ratified schema's `$id` still reads `...candidate` (DEC-096-14); the directive's own Addendum retains a false evidentiary sentence, though its ruling is sound and the correction already lives downstream in DEC-096-6; efficacy evidence is confirmation-only and self-authored, with no human acceptance gate of the kind EXEC-095's `WS_EFFICACY` had; and the envelope carries no content digests, which becomes material the moment Lane 2 persists one. Each is a governance act for a future directive.

**Lane 2 is not opened by this build**, and completing a prerequisite is not entry. Directive §9 gates the coordination plane behind this assembler precisely so that Lane 2 consumes *one* assembled contract instead of orchestrating the primitives itself — the failure mode the directive names and forbids. Directive §16 (how validated remediation learning may lawfully alter authoritative governance) remains explicitly deferred and is untouched.

---

`★ Insight ─────────────────────────────────────`
**Adversarial reading has a floor that execution does not.** Six review rounds — four internal, two external, one of them explicitly code-grounded rather than spec-only — found six real defects and still missed the seventh, because every one of them was a review *of documents and code*. The seventh appeared the instant the suite ran. Rounds 4 and 5 had each already taught a version of this ("a claim verified once was cited, not re-checked"; "none checked whether the constituent types expose every field the target needs"). This round adds the axis those two share a blind spot on: some properties of a system are only observable when it runs.

**A test can enforce an invariant nobody ever wrote down.** AC-5 was authored to mean "no writes." Because Lane 1 happened to route all file access through `load_graph()`, it *also* silently enforced "no filesystem I/O in `sgsl/*`" — for the entire life of the package, invisibly, because nothing ever tested the difference. When a new module finally separated the two readings, the cheap fix would have collapsed the ambiguity in the weaker direction with no decision record and no one the wiser. The durable output of this build is not the assembler; it is that the stronger reading is now written down, ruled on, and mechanically enforced package-wide.
`─────────────────────────────────────────────────`
