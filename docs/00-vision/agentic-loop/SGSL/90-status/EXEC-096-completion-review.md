# EXEC-096 — Completion Review Packet (GATE_COMPLETION)

**Status: SIGNED — PASS, 2026-09-02.** See the sign-off block in §7.
This packet is assembled evidence. Per EXEC-096's `GATE_COMPLETION`
workstream, `general-purpose`/`task-agent` denotes who assembles the review
packet, **never who decides** (`human_gate: true`, gate type
`decision-approved`). The decision in §7 was given by the human authority;
the agent recorded it.

- **Build**: SGSL-POST-L1-ASSEMBLER
- **EXEC-SPEC**: `docs/21-exec-spec/EXEC-096-sgsl-post-lane1-assembler.md`
- **Directive (sole scope authority)**: `docs/00-vision/agentic-loop/SGSL/00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md`
- **Review assembled**: 2026-09-01

---

## 1. Automated gate results

| Gate | Command | Result |
|---|---|---|
| `containment-baseline` (WS0) | 13-file `git hash-object` | exit 0 — sidecar persisted |
| `script-test` (WS1, WS2) | package import smoke | exit 0 |
| `test-pass` (WS3) | six scripts, all must exit 0 | **all six exit 0** |
| `containment-comparison` (WS3) | 13 hashes re-diffed vs. baseline | **exit 0 — byte-identical** |
| `decision-approved` (GATE_COMPLETION) | human act | **PENDING — this packet** |

Six-script detail: `test_sgsl_assembler.py` 0 · `test_sgsl_parity.py` 0 (11/11)
· `run_golden.py` 0 · `test_steward_report.py` 0 ·
`test_validate_regression.py` 0 · `test_governance_binding.py` 0.

The five pre-existing Lane-1 scripts staying GREEN is itself part of the
containment proof (directive §12: existing SGSL primitive invocation, never
modification).

## 2. WS3 proof results (10/10)

| Proof | Result |
|---|---|
| (a) success path validates against the RATIFIED schema, zero errors | pass |
| (a) mandatory negative fixture → `internal_failure`, same schema (DEC-096-12) | pass |
| (b1) 16 axis-invariant fields byte-identical to `-e3-contested.yaml` | pass |
| (b2) `status` + `human_decision_requirement` match **contested** specifically | pass |
| (c) 4 judgment-tier fields `None` on every result (7-call ledger) | pass |
| (d) consumer efficacy — Steward `e3` facts recovered from one object (§11) | pass |
| (e)(i) zero `get_evidence` call sites (DEC-096-8) | pass |
| (e)(ii) `derivation_record.capability_invoked == "semantic_mediation"` (DEC-096-9) | pass |
| (f)(i) `sgsl/*` performs no direct filesystem I/O (DEC-096-13) | pass — probe-verified non-vacuous |
| (f)(ii) adapter resolves RATIFIED contract, fails closed | pass |

Non-circularity: WS3 loads the ratified schema and runs the validator itself
rather than calling the assembler's own internal validation, so (a) does not
reduce to "the module agrees with itself." (b1)/(b2)'s group premises are
re-verified mechanically rather than cited — the exact failure mode round 4
caught in the EXEC-SPEC's own prior text.

## 3. Mid-build finding and its disposition (DEC-096-13)

WS3's **first execution** surfaced what six prior review rounds did not: an
AC-5 failure in `test_sgsl_parity.py`, whose real cause was architectural.
`sgsl/assembler.py` had become the first `sgsl/*.py` module ever to perform
filesystem I/O, opening the ratified schema itself.

AC-5 had historically encoded two invariants at once — its stated one
("SGSL performs no writes") and an accidental but real one ("`sgsl/*`
performs no direct filesystem I/O") — indistinguishable throughout Lane 1,
because every SGSL module acquired its artifacts through `load_graph()`.

Human disposition: **P0 boundary correction, not a Lane 1 redesign and not a
scan appeasement.** Schema acquisition moved behind a new top-level
infrastructure adapter, mirroring the existing posture:

```text
filesystem -> load_graph.py                     -> MultiDiGraph         -> SGSL
filesystem -> load_semantic_mediation_schema.py -> Draft202012Validator -> SGSL
```

Explicitly rejected:
- swapping `.open("r")` for `read_text(` — clears AC-5's scan (`read_text(`
  is absent from its forbidden list while `write_text(`/`write_bytes(` are
  present) while leaving the crossing intact;
- amending AC-5 — `test_sgsl_parity.py` is containment-hashed file #11, so
  editing it fails `containment-comparison` and is a governance act.

Reuse was checked before building, as the ruling required: the YAML read is
**not** reimplemented — the adapter delegates to `validate_graph.load_yaml`,
already shared by four modules, verified behaviourally identical to the prior
`yaml.safe_load` on this schema. Only the SGSL-tree path constant and the
compiled-validator construction are new, and neither had an existing home.

**Footprint amendment (recorded, not silent):** authorized new files 2 → 3.
EXEC-096's reuse-disposition block and WS2 `outputs` both updated.

## 4. Directive §13 failure conditions

| # | Condition | Fired? |
|---|---|---|
| 1 | assembly requires changing existing governance meaning | no |
| 2 | ratified schema cannot represent a lawful live result | no |
| 3 | a required field can only be populated through new judgment | no |
| 4 | evidence/provenance must be fabricated | no |
| 5 | requires raw graph traversal bypassing the SGSL boundary | no |
| 6 | Lane 2-specific coordination logic required | no |
| 7 | transport or distributed-runtime decisions required | no |

None fired. On (4) specifically: the fail-closed path carries
`derivation_record: None` rather than minting a fresh `graph_version` the
failing constituent never held — asserted by WS3.

## 5. Directive §14 success criteria — honest assessment

| Criterion | Assessment |
|---|---|
| a **committed** live callable constructs `SemanticMediationResult` | **NOT MET — see §6.** The callable is live and proven, but all artifacts are untracked in this worktree. |
| composes existing SGSL capabilities rather than duplicating their logic | met — `query_governance` + `evaluate_seam` only; ADR-066 verbs compose/normalize/bound |
| the real Loyalty `e3` path produces a complete lawful result | met — WS3(a)/(b) against live graph data |
| validates against the exact H9-ratified v0 schema | met — WS3(a), zero validator errors, ratified not candidate (WS3(f)(ii)) |
| live derivation provenance is present as required | met — WS3(e)(ii); fail-closed path carries none by design |
| semantic parity with the Lane 1 exemplar/oracle is preserved | met **as scoped by the directive's own Addendum (2026-08-31)** — parity over live-derivable facts; the four judgment-tier fields are lawfully null |
| no judgment-tier selection is introduced | met — WS3(c), unconditional over a 7-call ledger |
| no existing constitutional/Org-Graph mechanics duplicated or mutated | met — `containment-comparison` exit 0 across 13 files |
| a downstream consumer need not know the internal primitive call sequence | met — WS3(d), consumer closure-guarded via `__code__.co_names` |
| Lane 2 can treat SGSL as one stable semantic dependency | met at v0 cardinality-1; DEC-096-13 strengthens this by removing ad hoc repository-path reach from the semantic layer |

## 6. Open items the human must weigh before signing

1. **§14's "committed" criterion is not yet satisfied.** All five artifacts
   are untracked (`??`): `sgsl/assembler.py`,
   `load_semantic_mediation_schema.py`, `test_sgsl_assembler.py`,
   `EXEC-096-baseline-hashes.sha`, and the EXEC-SPEC itself. The directive
   and this packet are likewise uncommitted. On a literal reading the gate
   cannot pass until these are committed.
2. **DEC-096-14 — unfixed observation.** The ratified
   `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` carries
   `$id: "SEMANTIC-MEDIATION-SCHEMA-v0.candidate"` — the ratified contract
   still self-identifies as a candidate. Not fixed: it is a never-edit
   external dependency and correcting a ratified artifact's `$id` is a
   governance act. Surfaced here for the human authority.
3. **Scope of the DEC-096-13 invariant.** It is now enforced package-wide by
   WS3(f)(i). If any future SGSL module legitimately needs artifact access,
   it must go through an infrastructure adapter or the rule must be amended
   deliberately.
4. **The directive's own Addendum carries a false evidentiary sentence.**
   The Addendum (2026-08-31) states that the four judgment-tier fields are
   "the ONLY fields that differ between [the two checked-in instances];
   every other field is byte-identical." A direct diff, re-run 2026-09-02,
   shows **six** fields differ: the four judgment fields **plus `status` and
   `human_decision_requirement`**, both live-computed by
   `_promote_envelope_status` and neither judgment-tier.
   **The Addendum's ruling is unaffected** — "semantic parity means parity
   over live-derivable facts, and the four judgment-tier fields are excluded
   and lawfully null" stands independently of the miscount. Only the
   supporting sentence is wrong, and EXEC-096 already carries the correction
   downstream (DEC-096-6, third revision; WS3(b1)/(b2) split, which targets
   the CONTESTED instance specifically for those two fields).
   Not amended by this build: the Addendum is a human-authored governance
   act, and correcting it is the same class of act. Recorded here so the
   error is on the record rather than frozen silently at commit. A one-line
   amendment by the human authority would close it.

## 7. Sign-off block — TO BE COMPLETED BY THE HUMAN AUTHORITY

If and only if the human confirms §14's criteria are met (including the
committed-callable item in §6), the sign-off is directive §15's completion
claim **verbatim**, and nothing broader:

> **The Lane 1 SGSL semantic capabilities have been composed behind a live, schema-conformant consumer boundary. For the Loyalty `e3` exemplar, a caller can obtain the ratified `SemanticMediationResult` directly, with evidence and derivation provenance preserved, without reconstructing SGSL internals or crossing the ADR-066 judgment boundary. Lane 2 may now consume SGSL as a stable semantic prerequisite.**

This build explicitly does **not** claim, per §15's own exclusion list: that
SGSL is a generalized governance platform; that the constitutional graph is
mutable; that governance can self-correct; that Lane 2 is implemented; that
SGSL is exposed over MCP or another transport; or that the former Steward
judgment function has been automated.

Directive §16 (deferred constitutional evolution) remains explicitly out of
scope and is untouched by this build.

```
Signed: Vladimir Ivanov — human authority for this arc
Date:   2026-09-02
Decision:  [X] PASS    [ ] DO NOT PASS
```

**Provenance of this sign-off.** The decision was given by the human authority
in session on 2026-09-02 ("close the arc, commit EXEC-096's SGSL assembler
build"). It was recorded, not authored, by the assembling agent — GATE_COMPLETION
is `human_gate: true`, so the agent may assemble this packet but never decide it.

**§14's committed-callable criterion is satisfied by the commit that carries
this build**, which lands before this signed record in history. At the moment
this sign-off enters the repository, a committed live callable exists.

**Open items 2 and 4 in §6 are acknowledged and carried forward, not resolved
by this sign-off**: the ratified schema's `$id` still reads `...candidate`
(DEC-096-14), and the directive's Addendum retains a false evidentiary sentence
whose ruling is nonetheless sound. Both are governance acts for a future
directive. Neither blocks §14, and neither is claimed as fixed.

Refusal, or any §13 condition surfacing later, is fail-closed: nothing past
this point (Lane 2, directive §9) may be opened from this EXEC regardless of
gate outcome.
