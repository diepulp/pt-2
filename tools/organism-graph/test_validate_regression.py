#!/usr/bin/env python3
"""test_validate_regression.py — regression harness for the DA-hardening checks.

Two fixtures prove the checks added by the post-Phase-3 DA remediation actually
FIRE (green CI != correct — the checks must bite on the malformed case):

  fixture A (invented-organ)   -> SC-M5 reverse diff: an organ the constitution
                                  does not declare must be flagged.
  fixture B (bogus-provenance) -> the generated_from.constitution pointer must
                                  resolve on disk.

Both fixtures are built IN MEMORY from the live sidecar (not duplicated YAML) so
they cannot drift from the real mirror as it evolves. A guard first asserts the
pristine sidecar is GREEN, so a fixture going red proves the *mutation* tripped
the check, not pre-existing breakage.

Local-only, no pytest dependency (matches the tool's plain-script idiom).
  python tools/organism-graph/test_validate_regression.py   # green/red, nonzero on failure
"""
from __future__ import annotations

import copy
import sys

# validate_graph.py is a sibling module; its dir is sys.path[0] when this script
# is run directly, so the import resolves regardless of the caller's CWD.
from validate_graph import (
    SCHEMA_PATH,
    SIDECAR_PATH,
    load_yaml,
    validate,
)


def _has_error(rep, needle: str) -> bool:
    return any(needle in e for e in rep.errors)


def main() -> int:
    schema = load_yaml(SCHEMA_PATH)
    base = load_yaml(SIDECAR_PATH)
    failures: list[str] = []

    # Guard — the pristine sidecar must be GREEN, else the fixtures below prove
    # nothing (a red result could be pre-existing breakage, not the mutation).
    guard = validate(copy.deepcopy(base), schema)
    if not guard.ok:
        print("GUARD FAILED: pristine sidecar is not green; fix the sidecar first:")
        for e in guard.errors:
            print(f"  - {e}")
        return 1

    # Fixture A — invented organ (SC-M5 reverse diff).
    doc_a = copy.deepcopy(base)
    doc_a["nodes"].append({
        "id": "zz-invented-service",
        "type": "organ",
        "label": "not in the constitution",
        "status": "declared",
        "confidence": "explicit",
        "evidence": [{"path": "docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-CONSTITUTION-v0.md"}],
        "provenance": {"asserted_at": "2026-07-09"},
    })
    rep_a = validate(doc_a, schema)
    if _has_error(rep_a, "[tierA] invented organs"):
        print("PASS  fixture A (invented-organ): SC-M5 reverse diff fired.")
    else:
        failures.append("fixture A (invented-organ): expected a '[tierA] invented organs' "
                        f"error, got: {rep_a.errors or 'GREEN'}")

    # Fixture B — dangling provenance pointer.
    doc_b = copy.deepcopy(base)
    doc_b.setdefault("generated_from", {})["constitution"] = "docs/does/not/exist.md"
    rep_b = validate(doc_b, schema)
    if _has_error(rep_b, "[provenance] generated_from.constitution does not resolve"):
        print("PASS  fixture B (bogus-provenance): provenance-pointer check fired.")
    else:
        failures.append("fixture B (bogus-provenance): expected a '[provenance] ... does not "
                        f"resolve' error, got: {rep_b.errors or 'GREEN'}")

    if failures:
        print(f"\nREGRESSION RED ({len(failures)} failure(s)):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("\nREGRESSION GREEN: both DA-hardening checks fire on their malformed fixture.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
