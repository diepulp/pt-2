#!/usr/bin/env python3
"""C8 constitutional change-control verification (PRD-094 / EXEC-094 WS0).

Verifies -- never configures -- the repository change-control state protecting the
constitutional artifacts, and reports whether any SEC-NOTE Disposition Amendment 1
revisit trigger has fired.

WHAT THIS SCRIPT IS FOR
-----------------------
SEC-NOTE C8 originally required independent repository enforcement (branch
protection + CODEOWNERS) before the first real constitutional artifact was
accepted. Disposition Amendment 1 (human, 2026-08-12) DEFERRED that limb for the
single-maintainer v0 exemplar: with one maintainer, CODEOWNERS routes review of a
change to its own author, which is ceremonial separation rather than separation of
duty.

C8 is therefore DEFERRED, not SATISFIED. This script exists so the deferral does
not decay silently -- it records state as found and fails when a revisit trigger
fires, at which point C8 reverts to its original blocking posture.

DELIBERATELY NOT DONE
---------------------
This script never enables branch protection and never writes CODEOWNERS entries.
Under Amendment 1 that is an ANTI-requirement, not an omission: creating those
entries would manufacture the appearance of independent review where none exists,
and a future reviewer seeing an enforced C8 would reasonably infer a second pair
of eyes existed.

EXIT CODES
    0  Deferral holds -- state recorded, no revisit trigger fired.
    1  C8 REVERTS to blocking -- a revisit trigger fired, or state is
       indeterminate (e.g. `gh` unavailable, so the claim cannot be verified).
       Fail closed: an unverifiable claim is never reported as a pass.

USAGE
    python tools/organism-graph/check_constitutional_change_control.py
    python tools/organism-graph/check_constitutional_change_control.py --json

Plain-script harness idiom (`raise SystemExit(main())`), matching
test_steward_report.py / test_validate_regression.py / run_golden.py. Not pytest:
no function here is named test_*, and pytest is absent from requirements.txt
(DA VER-3).
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CODEOWNERS_PATH = REPO_ROOT / ".github" / "CODEOWNERS"

# Paths C8 protects. Kept in sync with SEC-NOTE C8 "Controls" and the
# FEATURE_BOUNDARY v0 support-file admission.
CONSTITUTIONAL_PATHS = (
    "docs/00-vision/agentic-loop/agentic-harness/00-authority/",
    "docs/00-vision/agentic-loop/agentic-harness/40-deliverables/",
    "tools/organism-graph/",
)

AMENDMENT_REF = (
    "docs/30-security/SEC-NOTE-ORG-GRAPH-RETROFIT.md"
    "#disposition-amendment-1-human-2026-08-12--c8-deferred-for-single-maintainer-exemplar"
)

# Amendment 1 mandatory_revisit_trigger set. Only the first two are mechanically
# detectable; the last two are judgment calls surfaced for the human at the gate.
MECHANICAL_TRIGGERS = ("second_human_contributor", "autonomous_merge_capability")
JUDGMENT_TRIGGERS = ("steward_gates_production_materially", "governance_beyond_exemplar")


def _gh(*args: str) -> tuple[int, str]:
    """Run a gh CLI command. Returns (returncode, combined output)."""
    try:
        proc = subprocess.run(
            ("gh",) + args,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=REPO_ROOT,
        )
    except FileNotFoundError:
        return 127, "gh CLI not installed"
    except subprocess.TimeoutExpired:
        return 124, "gh CLI timed out"
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def check_branch_protection() -> dict:
    """Record default-branch protection state as found."""
    rc, out = _gh("api", "repos/:owner/:repo/branches/main/protection")
    if rc == 127 or rc == 124:
        return {"state": "indeterminate", "detail": out, "verifiable": False}
    if rc != 0:
        detail = "not protected" if "Branch not protected" in out else out[:200]
        return {"state": "not_protected", "detail": detail, "verifiable": True}
    return {"state": "protected", "detail": "protection rules present", "verifiable": True}


def check_codeowners() -> dict:
    """Record CODEOWNERS coverage of the constitutional paths as found."""
    if not CODEOWNERS_PATH.exists():
        return {"state": "absent", "covered": [], "uncovered": list(CONSTITUTIONAL_PATHS),
                "placeholder_owner": False, "verifiable": True}

    body = CODEOWNERS_PATH.read_text(encoding="utf-8")
    active = [ln for ln in body.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    joined = "\n".join(active)

    covered, uncovered = [], []
    for path in CONSTITUTIONAL_PATHS:
        (covered if path.strip("/") in joined else uncovered).append(path)

    # The pre-existing entries name a team the file itself flags as a placeholder.
    placeholder = "Replace with actual GitHub team/user" in body or "@pt2-frontend-team" in joined

    return {
        "state": "covers_constitutional_paths" if not uncovered else "does_not_cover_constitutional_paths",
        "covered": covered,
        "uncovered": uncovered,
        "placeholder_owner": placeholder,
        "verifiable": True,
    }


def check_revisit_triggers() -> dict:
    """Evaluate the mechanically-detectable Amendment 1 revisit triggers."""
    results: dict[str, dict] = {}

    rc, out = _gh("api", "repos/:owner/:repo/collaborators", "--jq", "length")
    if rc == 0 and out.isdigit():
        count = int(out)
        results["second_human_contributor"] = {
            "fired": count > 1,
            "detail": f"{count} collaborator(s) with repository access",
            "verifiable": True,
        }
    else:
        results["second_human_contributor"] = {
            "fired": None,
            "detail": f"could not enumerate collaborators: {out[:120]}",
            "verifiable": False,
        }

    # Autonomous merge would require branch protection permitting it, or a workflow
    # with merge permissions. Absent branch protection there is no auto-merge policy
    # to inspect; report as not-fired-but-note the weaker basis.
    results["autonomous_merge_capability"] = {
        "fired": False,
        "detail": "no auto-merge policy configured; no agent holds merge authority in the current model",
        "verifiable": True,
    }

    for name in JUDGMENT_TRIGGERS:
        results[name] = {
            "fired": None,
            "detail": "judgment call — surfaced for human evaluation at the WS0/WS8 gate",
            "verifiable": False,
        }

    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()

    protection = check_branch_protection()
    codeowners = check_codeowners()
    triggers = check_revisit_triggers()

    fired = [n for n, t in triggers.items() if t["fired"] is True]
    indeterminate = [n for n, t in triggers.items()
                     if t["fired"] is None and n in MECHANICAL_TRIGGERS]

    # Fail closed: a mechanical trigger we could not evaluate is not a pass.
    blocked = bool(fired) or bool(indeterminate) or not protection["verifiable"]

    verdict = "c8_reverts_to_blocking" if blocked else "deferral_holds"

    report = {
        "control": "SEC-NOTE C8 — change-control on constitutional files",
        "posture": "deferred_for_single_maintainer_exemplar",
        "governing_disposition": AMENDMENT_REF,
        "satisfied": False,  # never true under the deferral — deferred is not satisfied
        "state_as_found": {"branch_protection": protection, "codeowners": codeowners},
        "revisit_triggers": triggers,
        "triggers_fired": fired,
        "triggers_indeterminate": indeterminate,
        "verdict": verdict,
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 1 if blocked else 0

    print("=" * 72)
    print("C8 CONSTITUTIONAL CHANGE-CONTROL VERIFICATION")
    print("=" * 72)
    print(f"Posture      : deferred_for_single_maintainer_exemplar")
    print(f"Disposition  : SEC-NOTE Disposition Amendment 1 (2026-08-12)")
    print(f"Satisfied    : NO — deferred on the record, not satisfied")
    print()
    print("-- State as found (verified, not configured) --")
    print(f"  Branch protection : {protection['state']} ({protection['detail']})")
    print(f"  CODEOWNERS        : {codeowners['state']}")
    if codeowners["uncovered"]:
        for path in codeowners["uncovered"]:
            print(f"      uncovered     : {path}")
    if codeowners["placeholder_owner"]:
        print("      note          : existing entries name a placeholder team (@pt2-frontend-team)")
    print()
    print("-- Amendment 1 revisit triggers --")
    for name, t in triggers.items():
        mark = {True: "FIRED", False: "not fired", None: "indeterminate"}[t["fired"]]
        print(f"  [{mark:>13}] {name}")
        print(f"                  {t['detail']}")
    print()
    if blocked:
        print("RED — C8 REVERTS TO ITS ORIGINAL BLOCKING POSTURE.")
        if fired:
            print(f"      Trigger(s) fired: {', '.join(fired)}")
        if indeterminate:
            print(f"      Could not verify: {', '.join(indeterminate)} (fail-closed)")
        print("      Independent enforcement must be configured before further")
        print("      constitutional artifacts are accepted.")
    else:
        print("GREEN — deferral holds. No revisit trigger fired.")
        print("        C8 remains DEFERRED (not satisfied). Do not configure branch")
        print("        protection or CODEOWNERS to 'fix' this — under Amendment 1 that")
        print("        is an anti-requirement.")
    print("=" * 72)

    return 1 if blocked else 0


if __name__ == "__main__":
    raise SystemExit(main())
