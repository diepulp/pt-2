# PRD-095 Baseline Hashes (AC-10 Containment Pre-Image)

## Purpose

This baseline is the AC-10 containment pre-image for PRD-095/EXEC-095's SGSL
Lane 1 v0 exemplar build. It is a content-hash snapshot of the
`tools/organism-graph/` core modules and `requirements.txt` taken **before**
any new SGSL code was added under `tools/organism-graph/sgsl/`. Containment
requires that this fixed set of files is not modified by the build, and that
no new dependency is introduced.

Captured via the `containment-baseline` gate command from EXEC-095's `gates:`
block:

```bash
git hash-object tools/organism-graph/queries.py tools/organism-graph/steward_report.py \
tools/organism-graph/validate_governance.py tools/organism-graph/load_graph.py \
tools/organism-graph/validate_graph.py tools/organism-graph/requirements.txt \
> docs/00-vision/agentic-loop/SGSL/90-status/PRD-095-baseline-hashes.sha
```

## Files hashed (fixed order)

| # | File | Blob hash |
|---|------|-----------|
| 1 | `tools/organism-graph/queries.py` | `0b36b7a5554166107eb899dca93c11cebcd27135` |
| 2 | `tools/organism-graph/steward_report.py` | `c072bc456342f32c69a7a09ab1b437aea6a02fb3` |
| 3 | `tools/organism-graph/validate_governance.py` | `8ba01e9bc75a5f84302ab22828b7787f43c4123d` |
| 4 | `tools/organism-graph/load_graph.py` | `40f3d1e7a4c2e7c9c61072bdd9120cc46da600ff` |
| 5 | `tools/organism-graph/validate_graph.py` | `3b1f706a5f9f80e11b7a611892ea92c23652f8dc` |
| 6 | `tools/organism-graph/requirements.txt` | `3c55e0618be9d6e3f1699ac8def15670f35d0618` |

## Captured

2026-08-31

## Downstream use

WS8's `containment-comparison` gate (Phase 8) will recompute these same 6
hashes, in this same order, and `diff` the result against this `.sha` file —
a non-zero diff exit means containment was violated (something in this fixed
file set changed, or a dependency was added/changed).
