# PRD-096 / EXEC-097 — Containment Baseline (WS0_BASELINE)

**Captured:** 2026-09-03, before any Lane 2 code existed.
**Revised:** 2026-09-03 after EXEC audit **P0-1** — split into two pre-images.

## Why there are two pre-images, not one

The first draft hashed `sgsl/*.py`, the ratified schema **and** `requirements.txt` into a single
exact-equality bundle. That was self-defeating: **WS11 is required to add the pinned runtime to
`requirements.txt`**, so WS12's `containment-comparison` would have failed *by design*.

The bundle conflated two different obligations:

| | Set | Obligation | WS12 proof |
|---|---|---|---|
| **A** | `sgsl/*.py` + ratified schema | **Forbidden** mutation (ADR-067-D §4.4, AC-20) | exact hash equality |
| **B** | `requirements.txt` | **Authorized controlled** mutation (WS11 pins the runtime) | delta *shape* |

EXEC-095 could bundle them because that build added zero dependencies and equality held
incidentally. The precedent does not transfer to a build whose entire Phase 1 is adding a pinned
runtime.

The delta proof is **stronger evidence than the hash was**, not a relaxation: a hash shows only
*that* something changed; the delta shows *what* changed and that only authorized additions
occurred, with nothing removed or altered.

## (A) Immutable set — `PRD-096-baseline-hashes.sha`

Exact equality required at WS12.

| # | Hash | File |
|---|---|---|
| 1 | `cd30a9b7a445a5e7102596c80c66588aef3574ba` | `tools/organism-graph/sgsl/assembler.py` |
| 2 | `259a56444748b2e865bfd3b7c09334190fec6289` | `tools/organism-graph/sgsl/contract.py` |
| 3 | `c524f8259d396c5fd70a4f2fb112acc16458582c` | `tools/organism-graph/sgsl/derivation.py` |
| 4 | `03f6a428ea000a00032c59bab61c87a88be42cd9` | `tools/organism-graph/sgsl/evidence.py` |
| 5 | `0072535dbbbb075d63e9dbdbcca66199be21fc6a` | `tools/organism-graph/sgsl/__init__.py` |
| 6 | `7395a64c8a1c77ca8bd3d72c1c51b401b2d37bbe` | `tools/organism-graph/sgsl/service.py` |
| 7 | `6d74915324fb46e3af0f34462dae3ff098274b3d` | `docs/.../SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml` |

```bash
cd tools/organism-graph
git hash-object sgsl/*.py \
  ../../docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml \
  | diff - ../../docs/00-vision/agentic-loop/SGSL/LANE-2/90-status/PRD-096-baseline-hashes.sha
```
Exit 0 = containment held. **Verified exit 0 at capture time.**

## (B) Controlled-delta set — `PRD-096-requirements-pre.txt`

Verbatim pre-image of `tools/organism-graph/requirements.txt` (6 lines: `pyyaml>=6.0`,
`jsonschema>=4.0`, `networkx>=3.0` plus comments).

WS12 passes when **zero `<` lines** (nothing removed or altered) and **every `>` line** is an exact
pinned requirement (`name==X.Y.Z`) named in `LANE-2-RUNTIME-PIN-RECORD.md`.

## Standing Lane 1 regression at capture time

All green under the canonical script runner (AC-21 — exit codes, never pytest counts):

| Module | Exit |
|---|---|
| `test_sgsl_parity.py` | 0 |
| `test_sgsl_assembler.py` | 0 |
| `run_golden.py` | 0 |
| `test_steward_report.py` | 0 |
| `test_governance_binding.py` | 0 |

## Carried lessons

- **From the EXEC-095 second-pass audit:** the gate command must *persist*, not print. A baseline
  that only writes to stdout leaves nothing to compare against. That defect shipped once in this
  arc and is not repeated.
- **From this build's audit (P0-1):** a containment proof must not put an *authorized* mutation
  inside an *exact-equality* bundle. Separate forbidden from controlled before writing the gate.
