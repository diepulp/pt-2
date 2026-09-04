"""WS6 — the operator surface: a CLI PAIR and NOTHING MORE (PRD-096 Appendix
A item 2, FIB §L Q6, §G, §K).

    list-pending-gates            reads the suspended case, its pending gate,
                                  preserved evidence and required authority
    grant-gate / deny-gate        writes the four human-only leaves, bound to
                                  case_id and the checkpoint id

NO UI. No "run-case", no "show-history", no "fork", no "reopen" — each would
be a new operator-visible surface, an expansion trigger under FIB §K. The
parser has exactly three subcommands and `test_lane2_human_gate.py` asserts
that count.

`--granted-by` IS EXPLICIT AND REQUIRED (DEC-097-10). It is never defaulted
from `$USER`, `os.getlogin()`, `getpass.getuser()`, a git identity or any
ambient principal: this module imports neither `os` nor `getpass` and reads
no environment. Omitting it is a usage error (exit 2) and NOTHING is written.
What the flag proves is ATTRIBUTION, not non-repudiation (PRD-096 §C.7).

`deny-gate` also takes `--route`: HG-4 is a member of the projected
`permitted_sdlc_routes` whether the human grants or declines it, and WS3's
`HumanGateClaims` carries no optional leaf (O-5 — not nullable, not
validated-empty). A denial authorizes nothing (`route_authorization` refuses
it); it is recorded so the human act remains evidence.

EXIT CODES (O-3 — asserted by the tests, in-process and by subprocess):
    0  done      1  refused (no pending gate, route not permitted, basis
    moved on resume — WS7 re-presents the gate on the moved basis, so run
    `list-pending-gates` again and decide afresh — write-path refusal)
    2  usage error (argparse)

STDLIB `argparse` ONLY (O-1). Click / Typer would each add a runtime
dependency the two-line approved delta does not admit.

Companions invoked (F-5): building-python-clis — subcommand structure and
exit-code discipline; Click/Typer and CliRunner rejected per O-1/O-3.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from dataclasses import asdict
from typing import Any, Sequence

from lane2.human_gate import DEFAULT_STORE, CaseStore, HumanGateError, PendingGate, record_gate_decision
from lane2.resume import semantic_basis
from lane2.write_authority import HumanGateClaims, WriteAuthorityError

__all__ = ["COMMANDS", "build_parser", "main"]

COMMANDS: tuple[str, ...] = ("list-pending-gates", "grant-gate", "deny-gate")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="lane2", description="Supervise the suspended e3 case: the human gate, and nothing else.")
    sub = p.add_subparsers(dest="command", required=True)

    ls = sub.add_parser(COMMANDS[0], help="read every suspended gate: pending gate, evidence, required authority")
    ls.add_argument("--store", type=pathlib.Path, default=DEFAULT_STORE)

    for name in COMMANDS[1:]:
        g = sub.add_parser(name, help=f"{name.split('-')[0]} the pending gate of one case")
        g.add_argument("--case-id", required=True)
        g.add_argument("--granted-by", required=True, help="operator identity — explicit, never derived (DEC-097-10)")
        g.add_argument("--route", required=True, help="a member of the projected permitted_sdlc_routes (HG-4)")
        g.add_argument("--rationale", required=True)
        g.add_argument("--store", type=pathlib.Path, default=DEFAULT_STORE)
    return p


def _view(p: PendingGate) -> dict[str, Any]:
    return {
        **p.payload,
        "bound_checkpoint_id": p.bound_checkpoint_id,
        "case_status": p.case.case_status,
        "human_gate_decisions": [asdict(d) for d in p.case.human_gate_decisions],
        # WS7 / oracle P12: what basis, established by which act and when, and
        # whether the last revalidation found it moved — from persisted state.
        "semantic_basis": semantic_basis(p.case),
    }


def main(argv: Sequence[str] | None = None) -> int:
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:  # argparse usage error — surfaced as a return code for in-process callers
        return int(exc.code or 0)

    if args.command == COMMANDS[0]:
        with CaseStore(args.store) as store:
            print(json.dumps([_view(p) for p in store.list_pending()], indent=2))
        return 0

    try:
        claims = HumanGateClaims(
            decision="grant" if args.command == "grant-gate" else "deny",
            granted_by=args.granted_by,
            rationale=args.rationale,
            selected_route=args.route,
        )
        with CaseStore(args.store) as store:
            record = record_gate_decision(store, args.case_id, claims)
    except (HumanGateError, WriteAuthorityError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(asdict(record), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
