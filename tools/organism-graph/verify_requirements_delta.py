"""EXEC-097 `requirements-delta` gate — MECHANICAL enforcement.

Audit P0-1 (second pass). An earlier gate read:

    diff PRE requirements.txt | grep -E '^[<>]' || true

`|| true` made it exit 0 no matter what changed, leaving the real requirement in
`pass_when` PROSE. That is the exact failure class this arc is designed against:
evidence that LOOKS mechanical while enforcement is documentary. This module
replaces it. Nonconformance exits NON-ZERO.

Audit P1 (third pass) — THE ALLOWLIST MUST NOT SELF-AUTHORIZE. Both
`requirements.txt` and the approved-delta file are produced by WS11. Checking
one against the other alone is CIRCULAR: WS11 could add `foo==1.2.3` to both
and the gate would go green while nothing was ever approved. The authority
anchor is therefore LANE-2-RUNTIME-PIN-RECORD.md — the AC-18 discharge artifact
that passes `artifact-review` and that a human actually reads. The approved
delta is DERIVED FROM IT rather than independently authored.

Proves three links, in order, so the chain terminates in the authority artifact:

  1. approved_delta == pins authorized by LANE-2-RUNTIME-PIN-RECORD.md §1
  2. NOTHING PRIOR CHANGED — no pre-image line deleted or altered.
  3. requirements_after - requirements_before == approved_delta, exactly, over
     REQUIREMENT lines (comments/blanks reported; they carry no dependency).

RESIDUAL LIMITATION, stated rather than hidden: the pin record is itself a WS11
output. This collapses TWO independently-editable lists into ONE human-reviewed
authority, so smuggling a dependency now requires editing the document a human
signs off — it does not make the anchor externally independent.

Arc convention: checks return a failure list; __main__ exits non-zero.
Cite `python3 verify_requirements_delta.py` and its EXIT CODE, never a pytest
count (PRD-096 AC-21, oracle admissibility rule 1).
"""
from __future__ import annotations
import difflib, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
STATUS = HERE / "../../docs/00-vision/agentic-loop/SGSL/LANE-2/90-status"
PRE = STATUS / "PRD-096-requirements-pre.txt"
APPROVED = STATUS / "PRD-096-approved-requirements-delta.txt"
POST = HERE / "requirements.txt"
PIN_RECORD = HERE / "../../docs/00-vision/agentic-loop/SGSL/LANE-2/30-reference/LANE-2-RUNTIME-PIN-RECORD.md"

# `| `langgraph` | **1.2.11** | MIT | ... |` in the pin record's §1 frozen-pins table.
_PIN_ROW = re.compile(r"^\|\s*`([A-Za-z0-9._-]+)`\s*\|\s*\*\*([A-Za-z0-9._-]+)\*\*\s*\|")


def authorized_pins_from_record() -> list[str]:
    """The AUTHORITY ANCHOR — AC-18's discharge artifact, not a machine list."""
    if not PIN_RECORD.exists():
        return []
    out = []
    for line in PIN_RECORD.read_text(encoding="utf-8").splitlines():
        m = _PIN_ROW.match(line.strip())
        if m:
            out.append(f"{m.group(1)}=={m.group(2)}")
    return out


def _lines(p: pathlib.Path) -> list[str]:
    return p.read_text(encoding="utf-8").splitlines()


def _is_requirement(line: str) -> bool:
    s = line.strip()
    return bool(s) and not s.startswith("#")


def check_delta() -> list[str]:
    fails: list[str] = []
    for p in (PRE, APPROVED, POST, PIN_RECORD):
        if not p.exists():
            fails.append(f"missing artifact: {p}")
    if fails:
        return fails

    pre, post, approved = _lines(PRE), _lines(POST), _lines(APPROVED)
    approved_reqs = [l.strip() for l in approved if _is_requirement(l)]

    # LINK 1 — the allowlist must trace to the authority artifact, not to itself.
    authorized = authorized_pins_from_record()
    if not authorized:
        fails.append(
            "LANE-2-RUNTIME-PIN-RECORD.md yielded NO authorized pins — the authority anchor is "
            "unreadable, so the approved delta cannot be validated as anything but self-authorized"
        )
    elif sorted(approved_reqs) != sorted(authorized):
        fails.append(
            "approved delta is NOT authorized by the pin record (self-authorization risk)\n"
            f"        approved_delta:      {sorted(approved_reqs)}\n"
            f"        pin record authorizes: {sorted(authorized)}"
        )

    inserted: list[str] = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, pre, post).get_opcodes():
        if tag == "delete":
            for l in pre[i1:i2]:
                fails.append(f"REMOVED a pre-existing line (forbidden): {l!r}")
        elif tag == "replace":
            for l in pre[i1:i2]:
                fails.append(f"ALTERED a pre-existing line (forbidden): {l!r}")
        elif tag == "insert":
            inserted += post[j1:j2]

    added_reqs = [l.strip() for l in inserted if _is_requirement(l)]
    if added_reqs != approved_reqs:
        fails.append(
            "added requirement lines do not equal the approved delta\n"
            f"        added:    {added_reqs}\n"
            f"        approved: {approved_reqs}"
        )
    for l in inserted:
        if not _is_requirement(l) and l.strip():
            print(f"      (note) added non-requirement line, carries no dependency: {l.strip()[:72]}")
    return fails


if __name__ == "__main__":
    f = check_delta()
    print(f"{'PASS' if not f else 'FAIL'}  requirements-delta: "
          f"after - before == approved_delta AND nothing prior removed/altered")
    for x in f:
        print(f"      - {x}")
    sys.exit(1 if f else 0)
