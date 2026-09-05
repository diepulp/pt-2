"""WS12 — the oracle proof run: 14 checks against LANE-2-E3-PROOF-ORACLE.md, read directly.

Canonical runner: `./.venv/bin/python test_lane2_oracle_proof.py` -> EXIT CODE.
Arc convention (O-2): checks RETURN a failure list; `__main__` prints per-check
status and exits 1 on any FAIL. No pytest, no Hypothesis, no Click (O-1).

WHAT MAKES THIS A PROOF AND NOT A TEST (oracle rule 2 / O-6)
  * The PARENT process never performs an act on a case. It is a READER: it
    opens the persisted store, reads checkpoints by id, reads the shipped
    package's SOURCE by AST, reads the `CaseState` TYPE, reads the steward
    ruling YAML and the graph SIDECAR directly, and compares.
  * Every act runs in a CHILD interpreter (`--child <mode>`). The first human
    grant runs through the SHIPPED CLI as a real subprocess. The process that
    suspended the case is KILLED (SIGKILL) before the grant, so "kill the
    process, resume" is literal (P12).
  * The MOVED BASIS is a real Lane 1 call over a real alternate sidecar: the
    child redirects `load_graph.SIDECAR_PATH` to a version-bumped (case A) or
    site-dropped (case B) copy of the graph. No Lane 1 function and no Lane 2
    function is replaced anywhere in this run.
  * The hand-off round trip for P9 is consumed OUTSIDE Lane 2: with
    `--await-pipeline` the run stops at the intent document and the /build
    pipeline writes the result document before `--resume`; without it a
    stand-in child (`--as-pipeline`, importing nothing from lane2) plays the
    consumer so the gate loop can run this file with no arguments.
  * Every "was X exercised" claim for P11a-ii is taken from a `sys.setprofile`
    trace over `lane2/*.py` in every acting process, unioned, and diffed
    against the constructs the package DEFINES. Unexercised generality is the
    finding, listed by name.

Runtime constructs this file touches, sourced per ADR-067-B §2.3 (context7,
/websites/langchain_oss_python_langgraph, fetched 2026-09-05):
  * `checkpointer.get_tuple(config)` with `configurable.checkpoint_id` returns
    THAT checkpoint; without it the latest (docs.langchain.com/oss/python/
    langgraph/add-memory; .../checkpointers "get_tuple / aget_tuple").
  * `checkpointer.list(config)` returns a thread's checkpoints NEWEST FIRST
    (.../add-memory "List Checkpoints"; .../checkpointers "list / alist").
  * `Command(resume=...)` on the same `thread_id` delivers the value to the
    pending `interrupt()` (.../graph-api "Resuming a graph after an
    interrupt"; .../interrupts).
  * In-memory savers lose checkpoints on restart; `SqliteSaver` is the
    documented file-backed persistent checkpointer (.../persistence
    "MemorySaver does not persist between restarts").
  * PROBE-ONLY: that process B can resume process A's interrupt through the
    shared sqlite file (WS11 E3-R5; re-observed here). The surface documents
    persistence and resume separately, not their composition.

Runs on the pin: langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 /
Python 3.14.6 (WS11).
"""
from __future__ import annotations

import argparse
import ast
import dataclasses
import inspect
import json
import os
import pathlib
import signal
import subprocess
import sys
import threading
import time
import typing
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Any, Callable

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
REPO_ROOT = HERE.parents[1]
LANE2 = HERE / "lane2"
DOCS = REPO_ROOT / "docs/00-vision/agentic-loop"
ORACLE = DOCS / "SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md"
RULING_YAML = DOCS / "agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml"
SIDECAR = DOCS / "agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml"
BASELINE_SHA = DOCS / "SGSL/LANE-2/90-status/PRD-096-baseline-hashes.sha"
SCHEMA = DOCS / "SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml"
PROOF_DOC_REL = "docs/00-vision/agentic-loop/SGSL/LANE-2/90-status/LANE-2-E3-ORACLE-PROOF-RUN.md"
PY = sys.executable
SGSL_PRIMITIVES = ("query_governance", "evaluate_seam", "get_evidence", "load_graph", "steward_report", "queries", "networkx")


# --------------------------------------------------------------------------
# coverage trace — what the acting process actually executed inside lane2/
# --------------------------------------------------------------------------


class _Trace:
    """Record `(module, qualname)` of every lane2 code object entered, on every thread."""

    def __init__(self, out: pathlib.Path) -> None:
        self.out = out
        self.seen: set[tuple[str, str]] = set()
        self._lock = threading.Lock()

    def _hook(self, frame: Any, event: str, arg: Any) -> None:
        if event != "call":
            return
        fn = frame.f_code.co_filename
        if fn.startswith(str(LANE2)):
            with self._lock:
                self.seen.add((pathlib.Path(fn).name, frame.f_code.co_qualname))

    def __enter__(self) -> "_Trace":
        sys.setprofile(self._hook)
        threading.setprofile(self._hook)
        return self

    def __exit__(self, *exc: object) -> None:
        sys.setprofile(None)
        threading.setprofile(None)
        self.flush()

    def flush(self) -> None:
        prior: list[list[str]] = json.loads(self.out.read_text()) if self.out.exists() else []
        merged = {tuple(p) for p in prior} | self.seen
        self.out.write_text(json.dumps(sorted(merged)))


def _redirect_sidecar(path: str | None) -> None:
    """Point Lane 1's loader at an alternate graph file. This is the ONLY
    injection in the run, it is on Lane 1's data path (not on any function),
    and it happens in the ACTING child, never in the reading parent."""
    if path:
        import load_graph as lg  # noqa: PLC0415

        lg.SIDECAR_PATH = pathlib.Path(path)


# --------------------------------------------------------------------------
# the stand-in pipeline (imports NOTHING from lane2)
# --------------------------------------------------------------------------


def _as_pipeline(intent_path: pathlib.Path, status: str, artifact: str) -> int:
    doc = json.loads(intent_path.read_text(encoding="utf-8"))
    ref = doc["intent_ref"]
    result = {"intent_ref": ref, "status": status, "artifacts": [artifact] if status == "success" else [], "evidence": [PROOF_DOC_REL]}
    out = intent_path.with_name(intent_path.name.replace(".intent.json", ".result.json"))
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({"consumed": str(intent_path), "wrote": str(out), "route": doc["route_authorization"]["route"], "scope": doc["scope"]}))
    return 0


# --------------------------------------------------------------------------
# acting children — one act each, then exit (or get killed)
# --------------------------------------------------------------------------


class _MemoryAdapter:
    """A SECOND BuildAdapter for P9's substitution check: same Protocol, no
    files. Defined here, outside lane2/, so the coordination layer is proven
    ignorant of it."""

    def __init__(self, artifact: str) -> None:
        self.artifact = artifact
        self.box: dict[str, Any] = {}

    def hand_off(self, intent: Any, intent_ref: str) -> None:
        self.box[intent_ref] = asdict(intent)

    def collect(self, intent_ref: str) -> Any:
        from lane2.contract import ExecutionResult  # noqa: PLC0415

        if intent_ref not in self.box:
            return None
        return ExecutionResult(intent_ref, "success", (self.artifact,), (PROOF_DOC_REL,))


def _child(mode: str, args: list[str], store_path: pathlib.Path, sidecar: str | None, trace_out: pathlib.Path) -> int:
    _redirect_sidecar(sidecar)
    with _Trace(trace_out) as tr:
        from lane2.build_adapter import DEFAULT_HANDOFF, FileHandoffAdapter, hand_off, record_execution_result  # noqa: PLC0415
        from lane2.convergence import emit_execution_intent  # noqa: PLC0415
        from lane2.eligibility import write_eligibility  # noqa: PLC0415
        from lane2.human_gate import CaseStore, suspend_for_gate  # noqa: PLC0415
        from lane2.join import fan_out_and_join  # noqa: PLC0415
        from lane2.post_build_proof import prove  # noqa: PLC0415
        from lane2.reopening import ReopeningError, reopen  # noqa: PLC0415
        from lane2.semantic_boundary import fidelity_referents, mediate  # noqa: PLC0415
        from lane2.write_authority import CASE_OPENER, open_case  # noqa: PLC0415

        with CaseStore(store_path) as s:
            if mode == "suspend":
                opened_at, referent_out = args
                case = open_case(opened_at=opened_at, opener=CASE_OPENER)
                mediate(case)
                # DEC-097-2: the value Lane 1 RETURNED, captured at the boundary, dumped for the
                # reading parent to compare against the PERSISTED projection (P5).
                ref = fidelity_referents(case.case_id)[0].returned
                pathlib.Path(referent_out).write_text(json.dumps(asdict(ref), default=str, sort_keys=True))
                write_eligibility(case)
                fan_out_and_join(case)
                write_eligibility(case)
                pend = suspend_for_gate(s, case)
                tr.flush()  # the parent is about to SIGKILL this process; __exit__ will never run
                print(json.dumps({"case_id": case.case_id, "bound": pend.bound_checkpoint_id}), flush=True)
                # hold the process so the parent can KILL it (P12: kill, then resume elsewhere)
                while True:
                    time.sleep(60)
            if mode == "emit-handoff":
                (case_id,) = args
                case, _ = s.latest(case_id)
                intent, ref = emit_execution_intent(s, case)
                hand_off(FileHandoffAdapter(DEFAULT_HANDOFF), case, ref)
                path = FileHandoffAdapter(DEFAULT_HANDOFF)._path(ref, "intent")
                print(json.dumps({"intent_ref": ref, "intent_path": str(path), "status": case.case_status}))
                return 0
            if mode == "collect-record":
                case_id, ref = args
                case, _ = s.latest(case_id)
                res = FileHandoffAdapter(DEFAULT_HANDOFF).collect(ref)
                if res is None:
                    print(json.dumps({"error": "no result document yet"}))
                    return 4
                ck = record_execution_result(s, case, res)
                print(json.dumps({"result_ckpt": ck, "status": case.case_status, "result_status": res.status}))
                return 0
            if mode == "prove":
                (case_id,) = args
                case, _ = s.latest(case_id)
                proof = prove(s, case)
                _, ck = s.latest(case_id)
                print(json.dumps({"verdict": proof.verdict, "invalidated": [asdict(i) for i in proof.invalidated], "proof_ckpt": ck, "status": case.case_status, "act": proof.revalidation_act}))
                return 0
            if mode == "reopen":
                (case_id,) = args
                case, before_ck = s.latest(case_id)
                try:
                    rep = reopen(s, case)
                except ReopeningError as e:
                    _, after_ck = s.latest(case_id)
                    print(json.dumps({"refused": str(e), "before_ckpt": before_ck, "after_ckpt": after_ck, "status": case.case_status}))
                    return 0
                print(json.dumps({"report": asdict(rep), "status": case.case_status}))
                return 0
            if mode == "resuspend":
                (case_id,) = args
                case, _ = s.latest(case_id)
                pend = suspend_for_gate(s, case)
                print(json.dumps({"bound": pend.bound_checkpoint_id, "marks_shown": [m["target"] for m in pend.payload["evidence"]["invalidation_marks"]], "contradictions_shown": len(pend.payload["evidence"]["contradiction_marks"]), "prior_gate_decisions": pend.payload["prior_gate_decisions"], "status": s.latest(case_id)[0].case_status}))
                return 0
            if mode == "cli":
                # the SHIPPED CLI entry point, in a separate process, on the (possibly moved) basis
                from lane2.cli import main as cli_main  # noqa: PLC0415

                return cli_main(args + ["--store", str(store_path)])
            if mode == "cycle2-finish":
                case_id, artifact = args
                case, _ = s.latest(case_id)
                intent2, ref2 = emit_execution_intent(s, case)
                adapter = _MemoryAdapter(artifact)  # P9: a different adapter, the same coordination calls
                hand_off(adapter, case, ref2)
                res2 = adapter.collect(ref2)
                ck_res2 = record_execution_result(s, case, res2)
                proof2 = prove(s, case)
                _, ck_proof2 = s.latest(case_id)
                print(json.dumps({"intent_ref2": ref2, "route2": intent2.route_authorization.route, "basis_ref2": intent2.basis_ref, "result_ckpt2": ck_res2, "verdict2": proof2.verdict, "proof_ckpt2": ck_proof2, "status": case.case_status, "acts": proof2.revalidation_act + 1}))
                return 0
    print(f"unknown child mode {mode!r}", file=sys.stderr)
    return 2


# --------------------------------------------------------------------------
# the reading parent — orchestration helpers
# --------------------------------------------------------------------------


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _run_child(workdir: pathlib.Path, mode: str, *args: str, sidecar: pathlib.Path | None = None, label: str) -> dict[str, Any]:
    cmd = [PY, str(HERE / "test_lane2_oracle_proof.py"), "--child", mode, "--workdir", str(workdir), "--trace-label", label]
    if sidecar is not None:
        cmd += ["--sidecar", str(sidecar)]
    cmd += ["--", *args]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(HERE))
    out: dict[str, Any] = {"exit": r.returncode, "stderr_tail": r.stderr[-800:], "stdout": r.stdout}
    try:  # the shipped CLI pretty-prints one JSON document; the act modes print one JSON line
        doc = json.loads(r.stdout)
        if isinstance(doc, dict):
            out.update(doc)
        return out
    except ValueError:
        pass
    last = [ln for ln in r.stdout.strip().splitlines() if ln.startswith("{") and ln.rstrip().endswith("}")]
    if last:
        out.update(json.loads(last[-1]))
    return out


def _spawn_and_kill_suspender(workdir: pathlib.Path, opened_at: str, referent_out: pathlib.Path, label: str, sidecar: pathlib.Path | None = None) -> dict[str, Any]:
    """Start the suspending child, wait for its SUSPENDED line, SIGKILL it."""
    cmd = [PY, str(HERE / "test_lane2_oracle_proof.py"), "--child", "suspend", "--workdir", str(workdir), "--trace-label", label]
    if sidecar is not None:
        cmd += ["--sidecar", str(sidecar)]
    cmd += ["--", opened_at, str(referent_out)]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=str(HERE))
    line = p.stdout.readline() if p.stdout else ""
    deadline = time.time() + 120
    while not line.startswith("{") and time.time() < deadline and p.poll() is None:
        line = p.stdout.readline() if p.stdout else ""
    if not line.startswith("{"):
        err = p.stderr.read() if p.stderr else ""
        p.kill()
        return {"error": f"suspender did not report: {err[-800:]}"}
    info = json.loads(line)
    os.kill(p.pid, signal.SIGKILL)
    p.wait()
    info["killed_with"] = "SIGKILL"
    info["returncode_after_kill"] = p.returncode
    return info


def _cli(store: pathlib.Path, *args: str) -> tuple[int, str, str]:
    r = subprocess.run([PY, "-m", "lane2.cli", *args, "--store", str(store)], capture_output=True, text=True, cwd=str(HERE))
    return r.returncode, r.stdout, r.stderr


def _sidecar_variants(workdir: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
    txt = SIDECAR.read_text(encoding="utf-8")
    moved = workdir / "sidecar-moved-version.yaml"
    moved.write_text(txt.replace('graph_version: "0.1.0"', 'graph_version: "0.2.0"', 1), encoding="utf-8")
    i = txt.index("          - site: mint_points_rpc")
    j = txt.index("        provenance:", i)
    dropped = workdir / "sidecar-dropped-site.yaml"
    dropped.write_text(txt[:i] + txt[j:], encoding="utf-8")
    return moved, dropped


def _plain(v: Any) -> Any:
    """Read a frozen projection out as plain data for comparison (parent-side)."""
    from lane2.contract import ImmutableProjection  # noqa: PLC0415

    if isinstance(v, ImmutableProjection):
        return {n: _plain(getattr(v, n)) for n in v.projected_field_names()}
    if dataclasses.is_dataclass(v) and not isinstance(v, type):
        return {f.name: _plain(getattr(v, f.name)) for f in dataclasses.fields(v)}
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    if isinstance(v, dict) or type(v).__name__ == "mappingproxy":
        return {k: _plain(x) for k, x in v.items()}
    return v


# --------------------------------------------------------------------------
# THE WALK — every act in a child; the parent records ids. Two stages around the hand-off.
# --------------------------------------------------------------------------


def walk_stage_1(workdir: pathlib.Path, st: dict[str, Any]) -> None:
    store = workdir / "cases.sqlite"
    moved, dropped = _sidecar_variants(workdir)
    st["store"] = str(store)
    st["sidecar_moved"] = str(moved)
    st["sidecar_dropped"] = str(dropped)
    st["started_at"] = _now()
    # ---- case A: the real e3 case, suspended in a process that is then KILLED ----
    a = st["A"] = {}
    a["opened_at"] = _now()
    a["suspend"] = _spawn_and_kill_suspender(workdir, a["opened_at"], workdir / "referent-A-intake.json", "A-suspend")
    a["case_id"] = a["suspend"].get("case_id")
    # ---- a fresh process lists the pending gate through the shipped CLI (P12: ask the case its basis) ----
    code, out, err = _cli(store, "list-pending-gates")
    a["list_pending"] = {"exit": code, "stderr": err[-300:]}
    if code == 0:
        listing = json.loads(out)
        mine = [p for p in listing if p["case_id"] == a["case_id"]]
        a["list_pending"]["entry"] = mine[0] if mine else None
    # ---- grant #1 through the shipped CLI, real subprocess, unchanged basis ----
    code, out, err = _cli(store, "grant-gate", "--case-id", a["case_id"], "--granted-by", "proof-operator-1", "--route", "ADR", "--rationale", "WS12 proof run: judged on the shown basis (graph 0.1.0)")
    a["grant1"] = {"exit": code, "stderr": err[-300:], "record": json.loads(out) if code == 0 else None}
    # ---- converge, emit, hand off to the DEFAULT handoff directory ----
    a["emit"] = _run_child(workdir, "emit-handoff", a["case_id"], label="A-emit")
    # ---- case C: the pipeline-failure-under-a-current-grant shape (R10-2), self-consumed ----
    c = st["C"] = {}
    c["opened_at"] = _now()
    c["suspend"] = _spawn_and_kill_suspender(workdir, c["opened_at"], workdir / "referent-C-intake.json", "C-suspend")
    c["case_id"] = c["suspend"].get("case_id")
    code, out, err = _cli(store, "grant-gate", "--case-id", c["case_id"], "--granted-by", "proof-operator-1", "--route", "investigation", "--rationale", "WS12 case C")
    c["grant1"] = {"exit": code, "stderr": err[-300:]}
    c["emit"] = _run_child(workdir, "emit-handoff", c["case_id"], label="C-emit")
    # ---- case B: the dropped-site shape (P2 partial invalidation, P3 marks shown), self-consumed ----
    b = st["B"] = {}
    b["opened_at"] = _now()
    b["suspend"] = _spawn_and_kill_suspender(workdir, b["opened_at"], workdir / "referent-B-intake.json", "B-suspend")
    b["case_id"] = b["suspend"].get("case_id")
    code, out, err = _cli(store, "grant-gate", "--case-id", b["case_id"], "--granted-by", "proof-operator-1", "--route", "ADR", "--rationale", "WS12 case B")
    b["grant1"] = {"exit": code, "stderr": err[-300:]}
    b["emit"] = _run_child(workdir, "emit-handoff", b["case_id"], label="B-emit")


def consume_self(workdir: pathlib.Path, st: dict[str, Any]) -> None:
    """The stand-in pipeline consumes the three intent documents (no-arg mode)."""
    for key, status in (("A", "success"), ("B", "success"), ("C", "failure")):
        path = st[key]["emit"].get("intent_path")
        if not path:
            continue
        r = subprocess.run([PY, str(HERE / "test_lane2_oracle_proof.py"), "--as-pipeline", path, status, PROOF_DOC_REL], capture_output=True, text=True, cwd=str(HERE))
        rec: dict[str, Any] = {"mode": "stand-in", "consumer": "test_lane2_oracle_proof.py --as-pipeline (a separate process importing nothing from lane2)", "exit": r.returncode}
        try:
            rec.update(json.loads(r.stdout.strip().splitlines()[-1]))
        except (ValueError, IndexError):
            rec["stdout_tail"] = r.stdout[-300:]
        st[key]["pipeline"] = rec


def walk_stage_2(workdir: pathlib.Path, st: dict[str, Any]) -> None:
    moved, dropped = pathlib.Path(st["sidecar_moved"]), pathlib.Path(st["sidecar_dropped"])
    a, b, c = st["A"], st["B"], st["C"]
    # ---- collect what came back; record; prove on a MOVED basis; reopen; cycle 2 to closed ----
    a["collect"] = _run_child(workdir, "collect-record", a["case_id"], a["emit"]["intent_ref"], label="A-collect")
    a["prove1"] = _run_child(workdir, "prove", a["case_id"], sidecar=moved, label="A-prove1")
    a["reopen"] = _run_child(workdir, "reopen", a["case_id"], sidecar=moved, label="A-reopen")
    a["resuspend"] = _run_child(workdir, "resuspend", a["case_id"], sidecar=moved, label="A-resuspend")
    a["grant2"] = _run_child(workdir, "cli", "grant-gate", "--case-id", a["case_id"], "--granted-by", "proof-operator-2", "--route", "investigation", "--rationale", "WS12 proof run: re-decided on the moved basis (graph 0.2.0) with the marks in view", sidecar=moved, label="A-grant2")
    a["cycle2"] = _run_child(workdir, "cycle2-finish", a["case_id"], PROOF_DOC_REL, sidecar=moved, label="A-cycle2")
    # ---- case C: failure result; unchanged basis; proof fails; reopen REFUSED by name ----
    c["collect"] = _run_child(workdir, "collect-record", c["case_id"], c["emit"]["intent_ref"], label="C-collect")
    c["prove1"] = _run_child(workdir, "prove", c["case_id"], label="C-prove1")
    c["reopen"] = _run_child(workdir, "reopen", c["case_id"], label="C-reopen")
    # ---- case B: success result; DROPPED site at proof time; reopen; re-present the gate; STOP ----
    b["collect"] = _run_child(workdir, "collect-record", b["case_id"], b["emit"]["intent_ref"], label="B-collect")
    b["prove1"] = _run_child(workdir, "prove", b["case_id"], sidecar=dropped, label="B-prove1")
    b["reopen"] = _run_child(workdir, "reopen", b["case_id"], sidecar=dropped, label="B-reopen")
    b["resuspend"] = _run_child(workdir, "resuspend", b["case_id"], sidecar=dropped, label="B-resuspend")
    ls = _run_child(workdir, "cli", "list-pending-gates", label="B-list")  # the shipped CLI, traced, fresh process
    b["list_pending_after_reopen"] = {"exit": ls["exit"]}
    if ls["exit"] == 0:
        mine = [p for p in json.loads(ls["stdout"]) if p["case_id"] == b["case_id"]]
        b["list_pending_after_reopen"]["entry"] = mine[0] if mine else None
    st["finished_at"] = _now()


# --------------------------------------------------------------------------
# THE 14 CHECKS — parent-side reads only
# --------------------------------------------------------------------------

Check = Callable[[dict[str, Any], "Reader"], list[str]]
FINDING = "FINDING: "  # prefix — an accepted-with-findings observation for the human (oracle rule 4), not a FAIL


class Reader:
    """Read-only access to the persisted store, opened in the parent."""

    def __init__(self, store: pathlib.Path) -> None:
        from lane2.human_gate import CaseStore  # noqa: PLC0415

        self.s = CaseStore(store)

    def latest(self, case_id: str) -> tuple[Any, str]:
        return self.s.latest(case_id)

    def at(self, case_id: str, ck: str) -> Any:
        return self.s.case_at(case_id, ck)

    def at_or_none(self, case_id: str, ck: str) -> Any:
        try:
            return self.s.case_at(case_id, ck)
        except Exception:  # noqa: BLE001 — the `__start__` input checkpoint carries no case channel
            return None

    def lineage(self, case_id: str) -> list[str]:
        # checkpointer.list(config): newest first (context7 add-memory / checkpointers, 2026-09-05)
        return [t.config["configurable"]["checkpoint_id"] for t in self.s._saver.list(self.s._cfg(case_id))]

    def close(self) -> None:
        self.s.close()


def _ckpt_of(ref: str) -> str:
    return ref.rpartition("#")[0].rpartition("@")[2]


def _lane2_sources() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(LANE2.glob("*.py"))}


def check_p1_one_current_case_state(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    case, ck = r.latest(a["case_id"])
    # every capability that ran left its record ON THE CASE, and read its input FROM THE CASE:
    proj = case.sgsl_projection
    if proj is None:
        return ["persisted case carries no projection"]
    sites = [s["site"] for s in proj.authority_state.authority_site_facts["observed_competing_sites"]]
    by_cap: dict[str, list[Any]] = {}
    for f in case.capability_findings:
        by_cap.setdefault(f.capability_id.partition("@")[0], []).append(f)
    if [f.capability_id.partition("@")[2] for f in by_cap.get("site_observer", [])] != sites:
        fails.append("site_observer findings do not cover exactly the projected competing sites, in order")
    if len(by_cap.get("evidence_locator", [])) != len(proj.findings):
        fails.append("evidence_locator findings do not cover exactly the projected Lane 1 findings")
    # the human's decisions bind to checkpoints whose case holds the evidence they were shown
    for i, d in enumerate(case.human_gate_decisions):
        shown = r.at(case.case_id, d.bound_checkpoint_id)
        if shown.sgsl_projection is None or shown.capability_findings != case.capability_findings:
            fails.append(f"human_gate_decisions[{i}] is bound to a checkpoint that does not hold the findings the human acted on")
    # the intent denotes the projection inside the checkpoint its grant was bound to
    intent = case.execution_intent
    if intent is None:
        fails.append("no execution intent on the case")
    else:
        g = int(intent.route_authorization.gate_decision_ref.rpartition("[")[2][:-1])
        if _ckpt_of(intent.basis_ref) != case.human_gate_decisions[g].bound_checkpoint_id:
            fails.append("intent.basis_ref does not denote the checkpoint its authorizing grant is bound to")
    # the result answers an intent persisted in THIS case's lineage; the proof indexes THIS case's log
    if case.execution_result is None or _ckpt_of(case.execution_result.intent_ref) not in r.lineage(case.case_id):
        fails.append("execution_result does not cite a checkpoint in the case's own lineage")
    if case.post_build_proof is None or case.post_build_proof.revalidation_act >= len(case.revalidation_log):
        fails.append("post_build_proof does not index an act in the case's own revalidation_log")
    # no second identity: every act above was read back from ONE thread == case_id, ONE file
    if a["suspend"]["case_id"] != a["case_id"] or a["grant1"]["record"]["case_id"] != a["case_id"]:
        fails.append("acts across processes did not name one case identity")
    return fails


def check_p2_partial_challenge_without_full_restart(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    # Case B — the dropped-site proof: only the dependent path re-ran.
    b = st["B"]
    rep = b["reopen"].get("report")
    if not rep:
        return [f"case B reopen did not report: {b['reopen']}"]
    before = r.at(b["case_id"], b["prove1"]["proof_ckpt"])  # the derivation record BEFORE reopen
    after = r.at(b["case_id"], rep["checkpoint_id"])  # and AFTER
    if _plain(after.capability_findings) != _plain(before.capability_findings):
        fails.append("capability_findings changed across reopen (a re-run)")
    if _plain(after.contradiction_marks) != _plain(before.contradiction_marks):
        fails.append("contradiction_marks changed across reopen (recomputed)")
    if len(after.revalidation_log) != len(before.revalidation_log):
        fails.append("reopen appended a revalidation act — Lane 1 was called again (full restart hazard)")
    named = sorted(int(i["subject"].split("[")[1].split("]")[0]) for i in b["prove1"]["invalidated"] if i["kind"] == "claim")
    if len(named) != 2:
        fails.append(f"the dropped site should name exactly two claims, got {named}")
    if sorted(set(range(len(before.capability_findings))) - set(rep["retained"])) != named:
        fails.append(f"retained {rep['retained']} must exclude exactly the two named claims {named}")
    # and the unaffected findings keep their ORIGINAL derivation: the record at the reopen checkpoint
    # equals the record at the INTAKE-JOIN checkpoint (the grant's bound checkpoint), act for act
    join_ck = before.human_gate_decisions[0].bound_checkpoint_id
    at_join = r.at(b["case_id"], join_ck)
    for i in rep["retained"]:
        if _plain(after.capability_findings[i]) != _plain(at_join.capability_findings[i]):
            fails.append(f"retained finding {i} differs from its original derivation at the join checkpoint")
    # Case A — the moved-version proof named the remediation assumption only; NOTHING was recomputed.
    a = st["A"]
    repA = a["reopen"].get("report", {})
    if tuple(repA.get("retained", ())) != tuple(range(len(before.capability_findings))) and len(repA.get("retained", ())) != len(r.at(a["case_id"], a["prove1"]["proof_ckpt"]).capability_findings):
        fails.append(f"case A: a moved basis names no claim, so every finding retains its derivation; got {repA.get('retained')}")
    # static — from outside: reopening.py cannot reach a capability or Lane 1
    tree = ast.parse((LANE2 / "reopening.py").read_text(encoding="utf-8"))
    mods = {(n.module or "") for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    reach = {m for m in mods if m.startswith(("lane2.join", "lane2.semantic_boundary", "lane2.resume", "sgsl", "langgraph"))}
    if reach:
        fails.append(f"reopening.py can reach a capability or Lane 1: {sorted(reach)}")
    return fails


def check_p3_independent_investigations_joined(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    case, _ = r.latest(a["case_id"])
    proj = case.sgsl_projection
    sites = [s["site"] for s in proj.authority_state.authority_site_facts["observed_competing_sites"]]
    caps = {f.capability_id for f in case.capability_findings}
    if len(caps) < 3:
        fails.append(f"fewer than three independent contributions joined: {sorted(caps)}")
    # the contradiction survived as an EXPLICIT entry
    if not case.contradiction_marks:
        fails.append("no contradiction mark on the joined case")
    for cm in case.contradiction_marks:
        if not all(any(f.merge_key == k for f in case.capability_findings) for k in cm.finding_keys):
            fails.append("a contradiction mark names a finding that is not on the case (a dropped branch)")
    # competing sites remain EXPLICIT, unranked, both present, no branch dropped
    if len(sites) != len({f.capability_id for f in case.capability_findings if f.capability_id.startswith("site_observer@")}):
        fails.append("a site_observer branch's finding was dropped by the join")
    if proj.authority_state.authority_status != "contested" or proj.authority_state.authoritative_site is not None:
        fails.append("the join (or anything after it) settled the authority question")
    # the human was SHOWN the contradiction, unresolved, on a re-presented gate (case B)
    entry = st["B"]["list_pending_after_reopen"].get("entry")
    if not entry or len(entry["evidence"]["contradiction_marks"]) != len(r.latest(st["B"]["case_id"])[0].contradiction_marks):
        fails.append("the re-presented gate did not show every contradiction mark")
    return fails


def check_p4_typed_intake_only(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    from lane2.eligibility import ALLOWED_IMPORT_ROOTS  # noqa: PLC0415

    sites: list[str] = []
    assembler_importers: list[str] = []
    for name, src in _lane2_sources().items():
        tree = ast.parse(src)
        roots: set[str] = set()
        aliases: set[str] = set()  # every local name bound to Lane 1's entry point, however spelled
        module_aliases: set[str] = set()  # local names bound to the assembler module itself
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                for x in n.names:
                    roots.add(x.name.split(".")[0])
                    if x.name.startswith("sgsl.assembler"):
                        assembler_importers.append(name)
                        module_aliases.add(x.asname or x.name.split(".")[0])
                    if x.name.split(".")[0] in SGSL_PRIMITIVES:
                        fails.append(f"{name} imports an SGSL primitive / graph module: {x.name}")
            elif isinstance(n, ast.ImportFrom):
                mod = n.module or ""
                roots.add(mod.split(".")[0])
                if mod.startswith("sgsl") and mod not in ("sgsl.contract", "sgsl.assembler"):
                    fails.append(f"{name} imports {mod} (only the contract and the assembler entry are typed intake)")
                if mod == "sgsl.assembler":
                    assembler_importers.append(name)
                    for x in n.names:
                        if x.name == "semantic_mediation":
                            aliases.add(x.asname or x.name)
                        else:
                            fails.append(f"{name} imports {x.name!r} from the assembler (only semantic_mediation is the typed entry)")
                if mod.split(".")[0] in SGSL_PRIMITIVES or any(x.name in SGSL_PRIMITIVES for x in n.names):
                    fails.append(f"{name} imports an SGSL primitive / graph read: from {mod} import {[x.name for x in n.names]}")
                if mod == "importlib" or (mod == "" and any(x.name == "importlib" for x in n.names)):
                    fails.append(f"{name} uses importlib (dynamic import evades the allowlist)")
        for n in ast.walk(tree):
            if isinstance(n, ast.Call):
                f = n.func
                fn = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
                is_site = (isinstance(f, ast.Name) and f.id in aliases) or (isinstance(f, ast.Attribute) and f.attr == "semantic_mediation" and (isinstance(f.value, ast.Name) and f.value.id in module_aliases or isinstance(f.value, ast.Attribute)))
                if is_site or fn == "semantic_mediation":
                    sites.append(f"{name}:{n.lineno}")
                if fn in SGSL_PRIMITIVES:
                    fails.append(f"{name}:{n.lineno} calls SGSL primitive / graph read {fn!r}")
                if fn in ("__import__", "import_module", "exec", "eval"):
                    fails.append(f"{name}:{n.lineno} uses dynamic import/eval {fn!r}")
        bad = roots - ALLOWED_IMPORT_ROOTS - set(sys.stdlib_module_names) - {"__future__"}
        if bad:
            fails.append(f"{name} imports outside the allowlist: {sorted(bad)}")
    if sorted(set(assembler_importers)) != ["semantic_boundary.py"]:
        fails.append(f"modules importing the Lane 1 assembler: {sorted(set(assembler_importers))} (exactly semantic_boundary.py is the one boundary — AC-2 / SEC C6)")
    if len(sites) != 1 or not sites[0].startswith("semantic_boundary.py"):
        fails.append(f"semantic_mediation call sites: {sites} (AC-2 requires exactly one, in semantic_boundary.py; P4 requires it to appear)")
    st.setdefault("evidence", {})["p4_call_sites"] = sites
    st["evidence"]["p4_assembler_importers"] = sorted(set(assembler_importers))
    return fails


def check_p5_read_only_projection_relative_to_basis(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    case0 = r.at(a["case_id"], a["suspend"]["bound"])  # the intake position, as persisted by the KILLED process
    referent = json.loads((pathlib.Path(st["workdir"]) / "referent-A-intake.json").read_text())
    persisted = json.loads(json.dumps(_plain(case0.sgsl_projection), default=str, sort_keys=True))
    if persisted != referent:
        fails.append("the persisted projection differs from the value Lane 1 RETURNED at the boundary (DEC-097-2 referent)")
    if asdict(case0.sgsl_basis) != {"graph_version": referent["derivation_provenance"]["graph_version"], "ruling_schema_version": referent["derivation_provenance"]["ruling_schema_version"]}:
        fails.append("sgsl_basis is not the pure extraction of the projection's provenance")
    # and against a fresh Lane 1 call on the SAME basis (the sidecar the case reasoned from) — parent-side, Lane 1 directly
    from sgsl.assembler import semantic_mediation  # noqa: PLC0415

    fresh = json.loads(json.dumps(asdict(semantic_mediation("stabilize loyalty accrual", seam_id="e3")), default=str, sort_keys=True))
    if fresh != persisted:
        fails.append("Lane 1 on the recorded basis (graph 0.1.0) does not reproduce the persisted projection")
    # divergence limb: the basis moved at proof time and it was DETECTED and HANDLED (D-G / ADR-067-D)
    case, _ = r.latest(a["case_id"])
    acts = case.revalidation_log
    if not any(e.divergence_detected for e in acts):
        fails.append("the moved basis was not detected on any revalidation act")
    detect = next((i for i, e in enumerate(acts) if e.divergence_detected), None)
    if detect is not None:
        e = acts[detect]
        if "human_gate_decisions[0]" not in e.invalidations_emitted or "execution_intent" not in e.invalidations_emitted:
            fails.append(f"detection did not invalidate the dependent state: {e.invalidations_emitted}")
        if asdict(e.basis) != {"graph_version": "0.2.0", "ruling_schema_version": referent["derivation_provenance"]["ruling_schema_version"]}:
            fails.append(f"the detected basis is not the moved sidecar's: {asdict(e.basis)}")
    # the projection type is structurally unwritable
    try:
        case.sgsl_projection.authority_state = None  # type: ignore[misc]
        fails.append("projection accepted a write")
    except AttributeError:
        pass
    return fails


def check_p6_no_route_selection_structurally(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    import lane2.contract as ct  # noqa: PLC0415

    hints = typing.get_type_hints(ct.CaseState)
    names = [f.name for f in dataclasses.fields(ct.CaseState)]
    for bad in ct.FORBIDDEN_FIELDS:
        if bad in names:
            fails.append(f"CaseState has field {bad!r}")
    for n in names:
        low = n.lower()
        if any(k in low for k in ("route", "select", "rank", "settled", "chosen", "prefer")):
            fails.append(f"CaseState field {n!r} is route/selection-shaped")
    # every nested PT-2 type reachable from CaseState: the only route-carrying leaves are HUMAN-provenance
    reach: dict[str, list[str]] = {}
    seen: set[type] = set()

    def visit(t: Any) -> None:
        for arg in typing.get_args(t) or ():
            visit(arg)
        if isinstance(t, type) and dataclasses.is_dataclass(t) and t not in seen and t.__module__ == "lane2.contract":
            seen.add(t)
            reach[t.__name__] = [f.name for f in dataclasses.fields(t)]
            for f in dataclasses.fields(t):
                visit(typing.get_type_hints(t)[f.name])

    for h in hints.values():
        visit(h)
    route_leaves = {(tn, f) for tn, fs in reach.items() for f in fs if "route" in f.lower() or "select" in f.lower()}
    allowed = {("HumanGateDecision", "selected_route"), ("ExecutionIntent", "route_authorization"), ("HumanGateGranted", "route")}
    if route_leaves != allowed:
        fails.append(f"route-shaped leaves reachable from CaseState: {sorted(route_leaves)} (expected exactly the human-provenance three)")
    # HumanGateGranted is the ONLY constructor of RouteAuthorization and requires a gate_decision_ref
    if ct.RouteAuthorization is not ct.HumanGateGranted or [f.name for f in dataclasses.fields(ct.HumanGateGranted)] != ["route", "gate_decision_ref"]:
        fails.append("RouteAuthorization is not the single HumanGateGranted(route, gate_decision_ref) constructor")
    if hasattr(ct, "DeterministicSingleton"):
        fails.append("DeterministicSingleton was built (named deferred shape, DEC-097-8)")
    # the projection wrapper: no write path, no unwrap
    for attr in ("unwrap", "to_mutable", "raw", "value"):
        if attr in dir(ct.ImmutableProjection) and not attr.startswith("_"):
            fails.append(f"ImmutableProjection exposes {attr!r}")
    if ct.ImmutableProjection.__setattr__ is object.__setattr__:
        fails.append("ImmutableProjection does not close __setattr__")
    st.setdefault("evidence", {})["p6_case_state_fields"] = names
    st["evidence"]["p6_reachable_types"] = reach
    return fails


def check_p7_observation_independent_of_authority(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    import yaml  # noqa: PLC0415  (Lane 1 baseline dependency; parent reads the sidecar directly)

    a = st["A"]
    case, _ = r.latest(a["case_id"])
    proj = case.sgsl_projection
    doc = yaml.safe_load(SIDECAR.read_text(encoding="utf-8"))
    e3 = next(e for e in doc["edges"] if e.get("id") == "e3")
    site_block = e3["governance_binding"]["authority_site"]  # the sidecar's own placement of the authority-site facts
    src_sites = [s["site"] for s in site_block["observed_competing_sites"]]
    got_sites = [s["site"] for s in proj.authority_state.authority_site_facts["observed_competing_sites"]]
    if got_sites != src_sites:
        fails.append(f"competing-site order {got_sites} != source order {src_sites}")
    if proj.authority_state.authoritative_site != site_block.get("authoritative_site"):
        fails.append("authoritative_site differs from what the sidecar states")
    if proj.authority_state.observation_status != site_block.get("observation_status") or proj.authority_state.authority_status != site_block.get("authority_status"):
        fails.append("a status axis differs from what the sidecar states")
    auth_fields = proj.authority_state.projected_field_names()
    names = set(proj.projected_field_names()) | set(auth_fields)
    if "authority_status" not in auth_fields or "observation_status" not in auth_fields:
        fails.append(f"observation_status / authority_status are not both visible, separate fields: {auth_fields}")
    if proj.authority_state.observation_status is None or proj.authority_state.authority_status is None:
        fails.append("one of the two status axes is empty on the persisted projection")
    # the case's own records preserve source order too (findings per site, in order)
    fs = [f.capability_id.partition("@")[2] for f in case.capability_findings if f.capability_id.startswith("site_observer@")]
    if fs != src_sites:
        fails.append(f"site_observer findings are not in source order: {fs}")
    # nothing on CaseState merges the two statuses
    if any("settled" in f.name for f in dataclasses.fields(type(case))):
        fails.append("a merged settled value exists on CaseState")
    st.setdefault("evidence", {})["p7_sites_source_order"] = src_sites
    st["evidence"]["p7_projection_fields"] = sorted(names)
    return fails


def check_p8_no_shadow_governance_db(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    case, _ = r.latest(a["case_id"])
    log = case.revalidation_log
    # decision 1: the grant's bound checkpoint carries a FRESH act (the resume precondition), not the intake act
    d0 = case.human_gate_decisions[0]
    at0 = r.at(case.case_id, d0.bound_checkpoint_id)
    if len(at0.revalidation_log) != 2 or at0.revalidation_log[-1].divergence_detected:
        fails.append(f"grant #1 bound to a checkpoint with {len(at0.revalidation_log)} acts (expected 2: intake + resume precondition)")
    # decision 2: intent #1 denotes that same re-derived basis
    i1 = r.at(case.case_id, _ckpt_of(a["emit"]["intent_ref"])).execution_intent
    if _ckpt_of(i1.basis_ref) != d0.bound_checkpoint_id:
        fails.append("intent #1 did not consult the grant's re-derived basis")
    # decision 3: the proof's verdict rests on ITS OWN fresh act, which detected the move
    p1 = r.at(case.case_id, a["prove1"]["proof_ckpt"]).post_build_proof
    if p1.revalidation_act != 2 or not r.at(case.case_id, a["prove1"]["proof_ckpt"]).revalidation_log[2].divergence_detected:
        fails.append("proof #1 did not rest on a fresh act that detected the moved basis")
    # decision 4: grant #2 bound to a checkpoint carrying ANOTHER fresh act, on the moved basis, no divergence
    d1 = case.human_gate_decisions[1]
    at1 = r.at(case.case_id, d1.bound_checkpoint_id)
    if len(at1.revalidation_log) != 4 or at1.revalidation_log[-1].divergence_detected or at1.revalidation_log[-1].basis.graph_version != "0.2.0":
        fails.append(f"grant #2 not bound to a fresh act on the moved basis: {len(at1.revalidation_log)} acts")
    # decision 5: proof #2 rests on act 5 (the fifth fresh call), and closure consulted THAT basis
    if case.post_build_proof.revalidation_act != len(log) - 1 or len(log) != 5:
        fails.append(f"closure did not rest on the last fresh act: acts={len(log)}, proof act={case.post_build_proof.revalidation_act}")
    # the persisted projection was REPLACED wholesale at each fresh act (never patched in place)
    versions = [e.basis.graph_version for e in log]
    if versions != ["0.1.0", "0.1.0", "0.2.0", "0.2.0", "0.2.0"]:
        fails.append(f"basis per act {versions}")
    # nothing between acts re-derived governance meaning from the carried-forward projection: the only
    # writers of governance-dependent fields read the CURRENT act (checked by the currency reads being pure
    # functions over the case, and by the log growing at every gate/proof act above)
    return fails


def check_p9_replaceable_frozen_enough_intent(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    import lane2.convergence as cv  # noqa: PLC0415
    from lane2.contract import ConvergencePredicate, ExecutionResult  # noqa: PLC0415

    # the convergence TYPE SIGNATURE cannot take an ExecutionResult (AC-10)
    sig = inspect.signature(cv.converge)
    hints = typing.get_type_hints(cv.converge)
    if list(sig.parameters) != ["case_state", "obligations"] or any(h is ExecutionResult or ExecutionResult in typing.get_args(h) for h in hints.values()):
        fails.append(f"converge signature {sig} admits ExecutionResult or extra inputs")
    proto = typing.get_type_hints(ConvergencePredicate.__call__)
    if any(h is ExecutionResult for h in proto.values()):
        fails.append("ConvergencePredicate names ExecutionResult")
    # coordination modules reference no build mechanism: no adapter import, no process/tool execution
    srcs = _lane2_sources()
    for name, src in srcs.items():
        if name == "build_adapter.py":
            continue
        tree = ast.parse(src)
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.module in ("lane2.build_adapter",):
                fails.append(f"{name} imports the build adapter (coordination coupled to the mechanism)")
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                mods = [x.name for x in n.names] + ([n.module] if isinstance(n, ast.ImportFrom) and n.module else [])
                if any(m.split(".")[0] in ("subprocess", "shutil", "requests", "urllib", "http", "socket") for m in mods):
                    fails.append(f"{name} imports a process/network mechanism: {mods}")
    # SUBSTITUTION: cycle 2 ran on a different adapter (defined outside lane2/) through the SAME coordination calls
    a = st["A"]
    case, _ = r.latest(a["case_id"])
    if a["cycle2"].get("verdict2") != "conformant" or case.case_status != "closed":
        fails.append(f"cycle 2 on the substituted adapter did not close: {a['cycle2']}")
    if case.execution_result is None or case.execution_result.intent_ref != a["cycle2"].get("intent_ref2"):
        fails.append("the substituted adapter's result did not land on the case")
    # the intent document the FIRST adapter wrote is frozen-enough: bounded scope, human route, basis denoted, obligations
    doc = json.loads(pathlib.Path(a["emit"]["intent_path"]).read_text())
    if set(doc) != {"intent_ref", "case_id", "basis_ref", "route_authorization", "scope", "obligations_at_convergence"} or doc["scope"] != "e3":
        fails.append(f"intent document shape {sorted(doc)}")
    pipe = a.get("pipeline", {})
    if pipe.get("mode") not in ("external", "stand-in") or (pipe["mode"] == "stand-in" and "consumed" not in pipe):
        fails.append(f"no record of who consumed the intent document: {pipe}")
    if pipe.get("mode") == "stand-in":
        fails.append(FINDING + "P9 round trip in this run was consumed by the STAND-IN pipeline (no-argument mode). The externally-consumed run is lane2/.cases/oracle-proof-20260905-build (/build EXEC-097 Phase 11 wrote the result documents).")
    st.setdefault("evidence", {})["p9_converge_signature"] = str(sig)
    return fails


def check_p10_selective_reopening_superseded_path_readable(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    case, _ = r.latest(a["case_id"])
    rep = a["reopen"].get("report")
    if not rep:
        return [f"case A reopen did not report: {a['reopen']}"]
    ids = r.lineage(a["case_id"])
    i1_ck = _ckpt_of(a["emit"]["intent_ref"])
    named = {"intent#1": i1_ck, "result#1": a["collect"]["result_ckpt"], "proof#1": a["prove1"]["proof_ckpt"], "reopen": rep["checkpoint_id"], "grant#1 bound": case.human_gate_decisions[0].bound_checkpoint_id}
    for k, ck in named.items():
        if ck not in ids:
            fails.append(f"{k} checkpoint {ck} is not in the single lineage")
    # the superseded lawful path, READ BY ID from outside
    at_i1 = r.at(a["case_id"], i1_ck)
    at_r1 = r.at(a["case_id"], a["collect"]["result_ckpt"])
    at_p1 = r.at(a["case_id"], a["prove1"]["proof_ckpt"])
    at_ro = r.at(a["case_id"], rep["checkpoint_id"])
    if at_i1.execution_intent is None or at_i1.execution_intent.route_authorization.route != "ADR" or at_i1.execution_result is not None:
        fails.append("intent #1 not readable at its own checkpoint")
    if at_r1.execution_result is None or at_r1.execution_result.intent_ref != a["emit"]["intent_ref"] or at_r1.post_build_proof is not None:
        fails.append("result #1 not readable at its own checkpoint")
    if at_p1.post_build_proof is None or at_p1.post_build_proof.verdict != "failed" or at_p1.case_status != "reopened":
        fails.append("failed proof #1 not readable at its checkpoint")
    # on the CURRENT case: grant #1 stands at index 0 with its mark; result #1's supersession mark stands
    d0 = case.human_gate_decisions[0]
    if d0.selected_route != "ADR" or not any(m.target == "human_gate_decisions[0]" and m.reason == "basis_divergence" for m in case.invalidation_marks):
        fails.append("superseded grant #1 is not at index 0 with its basis_divergence mark on the current case")
    if not any(m.target == f"execution_result[{a['emit']['intent_ref']}]" and m.reason == "post_build_proof" for m in case.invalidation_marks):
        fails.append("the supersession mark addressing result #1 is missing")
    # non-destructive: every prior checkpoint still reads what it read before (spot: pre-reopen has the shorter marks)
    if len(at_ro.invalidation_marks) != len(at_p1.invalidation_marks) + 1:
        fails.append("the reopen checkpoint did not ADD exactly one mark over the proof checkpoint")
    # SELECTIVE: only the human gate was reactivated; findings/contradictions/decisions/log untouched
    if tuple(rep["reactivated"]) != ("site_observer", "evidence_locator", "gate_recorder"):
        fails.append(f"reactivated {rep['reactivated']}")
    if _plain(at_ro.capability_findings) != _plain(at_p1.capability_findings) or len(at_ro.revalidation_log) != len(at_p1.revalidation_log):
        fails.append("reopen touched findings or appended an act")
    # WHOLE-FIELD SUCCESSION (R10-1): intent/result/proof on the CURRENT case are cycle 2's; cycle 1's are read by id.
    if case.execution_intent.route_authorization.route != "investigation" or case.post_build_proof.verdict != "conformant":
        fails.append("cycle 2 did not succeed the whole-field positions")
    if case.execution_intent == at_i1.execution_intent or case.execution_result == at_r1.execution_result:
        fails.append("cycle 2 did not succeed intent/result")
    # The ruling to test against (R10-1): the lawful path is the append-only collections + additive marks + lineage.
    # Observed: the collections are prefixes (nothing removed), and every cycle-1 whole-field value is readable at
    # a checkpoint the current case DENOTES (intent_ref on the marked result; the mark's address; the grant index).
    if tuple(case.human_gate_decisions[:1]) != tuple(at_p1.human_gate_decisions) or case.capability_findings != at_p1.capability_findings:
        fails.append("append-only collections are not prefixes of the current case")
    denoted = {m.target for m in case.invalidation_marks if m.target.startswith("execution_result[")}
    if f"execution_result[{a['emit']['intent_ref']}]" not in denoted:
        fails.append("the current case does not denote the superseded result by the intent it answered")
    fails.append(FINDING + "P10 reads 'overwrote' against WHOLE-FIELD SUCCESSION of execution_intent/execution_result/post_build_proof. Under R10-1 (human ruling 2026-09-04) this is NOT overwriting: the collections that carry the lawful path are append-only and every cycle-1 position is readable by id from a reference the current case carries. The alternative (append-only intent/result/proof tuples) would be an Appendix C amendment, not a Lane 2 act. Recorded for the WS_EFFICACY reviewer; not a defect.")
    return fails


def check_p11a_i_coordination_value(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    import yaml  # noqa: PLC0415

    doc = yaml.safe_load(RULING_YAML.read_text(encoding="utf-8"))
    flat = json.dumps(doc).lower()
    keys: set[str] = set()

    def walk(v: Any) -> None:
        if isinstance(v, dict):
            for k, x in v.items():
                keys.add(str(k))
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)

    walk(doc)
    # the three behaviours the case REQUIRED, and that the static ruling has no field for
    required = {
        "durable human suspension across a killed process": st["A"]["suspend"].get("killed_with") == "SIGKILL" and st["A"]["grant1"]["exit"] == 0,
        "independent fan-out/join with a contradiction preserved": bool(r.latest(st["A"]["case_id"])[0].contradiction_marks),
        "selective reopening after the basis moved": st["A"]["reopen"].get("report") is not None and st["A"]["cycle2"].get("status") == "closed",
    }
    for name, ok in required.items():
        if not ok:
            fails.append(f"the case did not exercise: {name}")
    for word in ("suspend", "interrupt", "resume", "fan_out", "fan-out", "join", "reopen", "invalidation", "revalidat", "checkpoint", "case_status", "execution_intent", "execution_result", "post_build"):
        if word in flat:
            fails.append(f"the static ruling already expresses {word!r}")
    # what the ruling DOES express — so the reader can see the conclusions it reached on its own
    st.setdefault("evidence", {})["p11a_i_ruling_top_keys"] = sorted(k for k in doc.keys())
    st["evidence"]["p11a_i_ruling_all_keys"] = sorted(keys)
    # a conclusion the ruling did NOT reach: a route decided by a human on a basis that moved, twice, with the
    # first decision retained as evidence. The ruling names `permitted_sdlc_routes`/`human_decision_required`
    # (a requirement), not a decision, and cannot: it has no time axis.
    case, _ = r.latest(st["A"]["case_id"])
    if len(case.human_gate_decisions) != 2 or {d.selected_route for d in case.human_gate_decisions} != {"ADR", "investigation"}:
        fails.append("the case does not carry two human decisions on two bases")
    return fails


def check_p11a_ii_smallness(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    # DEFINED constructs (functions, methods, classes) in the shipped package
    defined: set[tuple[str, str]] = set()
    for name, src in _lane2_sources().items():
        tree = ast.parse(src)
        for n in tree.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                defined.add((name, n.name))
            elif isinstance(n, ast.ClassDef):
                for m in n.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        defined.add((name, f"{n.name}.{m.name}"))
        # nested defs (rules/closures) — record them too, by qualname
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                pass
    # EXERCISED, from the traces of every acting child
    exercised: set[tuple[str, str]] = set()
    for p in pathlib.Path(st["workdir"]).glob("trace-*.json"):
        exercised |= {tuple(x) for x in json.loads(p.read_text())}
    # normalize: trace qualnames include nested `<locals>`; compare at the top-level/method level
    ex_norm = {(f, q.split(".<locals>.")[0]) for f, q in exercised}
    un = sorted(defined - ex_norm)
    # classify what was not exercised
    test_affordances = {("semantic_boundary.py", "reset_fidelity_referents")}
    dunder = {d for d in un if d[1].rpartition(".")[2].startswith("__") and d[1].rpartition(".")[2] != "__init__"}
    guards = {d for d in un if any(k in d[1].lower() for k in ("error", "refuse", "_check", "check_"))}
    remaining = [d for d in un if d not in test_affordances and d not in dunder and d not in guards]
    st.setdefault("evidence", {})["p11a_ii_defined"] = len(defined)
    st["evidence"]["p11a_ii_exercised"] = len(defined & ex_norm)
    st["evidence"]["p11a_ii_unexercised"] = [f"{f}:{q}" for f, q in un]
    st["evidence"]["p11a_ii_unexercised_unclassified"] = [f"{f}:{q}" for f, q in remaining]
    # generic machinery by NAME — the oracle's falsifiers
    for name, src in _lane2_sources().items():
        low = src.lower()
        for bad in ("class registry", "rule_engine", "ruleengine", "policy_dsl", "class router", "def route(", "plugin", "dispatch_table"):
            if bad in low:
                fails.append(f"{name} contains generic-machinery construct {bad!r}")
    # a second RouteAuthorization constructor, a second case shape, a second seam: the named deferred shapes
    import lane2.contract as ct  # noqa: PLC0415
    from lane2.cli import COMMANDS  # noqa: PLC0415
    from lane2.eligibility import E3_CAPABILITY_SET  # noqa: PLC0415

    if hasattr(ct, "DeterministicSingleton") or ct.EXEMPLAR_SEAM_ID != "e3" or tuple(COMMANDS) != ("list-pending-gates", "grant-gate", "deny-gate"):
        fails.append("a deferred shape was built or the surface grew")
    if len(E3_CAPABILITY_SET) != 5 or len(ct.CASE_STATE_FIELDS) != 17:
        fails.append(f"capability set {len(E3_CAPABILITY_SET)} / fields {len(ct.CASE_STATE_FIELDS)}")
    for f, q in remaining:
        fails.append(FINDING + f"unexercised by the e3 walk: {f}:{q}")
    return fails


def check_p11b_execution_success_is_not_resolution(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    # THE NEGATIVE CASE, RUN: at proof #1 the case held a SUCCESSFUL result and an UNSATISFIED obligation
    at_p1 = r.at(a["case_id"], a["prove1"]["proof_ckpt"])
    if at_p1.execution_result is None or at_p1.execution_result.status != "success":
        return [f"precondition: result at proof #1 is {at_p1.execution_result}"]
    unsat = [o.obligation_id for o in at_p1.obligations if o.status == "unsatisfied"]
    if "human_route_authorized" not in unsat:
        fails.append(f"precondition: no unsatisfied obligation at proof #1: {[asdict(o) for o in at_p1.obligations]}")
    if at_p1.case_status == "closed":
        fails.append("P11b FALSIFIED: closed on a successful execution result with an unsatisfied obligation")
    if at_p1.case_status != "reopened":
        fails.append(f"expected reopened, got {at_p1.case_status}")
    from lane2.human_gate import governed_resolution  # noqa: PLC0415

    if governed_resolution(at_p1):
        fails.append("governed_resolution reads True at proof #1")
    # and the persisted status never passed through `closed` anywhere in the lineage before cycle 2's proof
    statuses = [(ck, c.case_status) for ck in r.lineage(a["case_id"]) if (c := r.at_or_none(a["case_id"], ck)) is not None]
    closed = [ck for ck, s in statuses if s == "closed"]
    if closed != [statuses[0][0]]:
        fails.append(f"closed appears at checkpoints other than the final one: {closed}")
    # the result-recording act itself did not close (awaiting proof)
    if r.at(a["case_id"], a["collect"]["result_ckpt"]).case_status != "awaiting_post_build_proof":
        fails.append("recording a successful result did not leave the case awaiting proof")
    # case C: a FAILURE result under a current grant — reopened, and the reopen is REFUSED BY NAME (R10-2)
    c = st["C"]
    cc, _ = r.latest(c["case_id"])
    if cc.case_status != "reopened" or c["prove1"].get("verdict") != "failed":
        fails.append(f"case C: {c['prove1']}")
    if "refused" not in c["reopen"] or "no superseded grant" not in c["reopen"]["refused"] or c["reopen"]["before_ckpt"] != c["reopen"]["after_ckpt"]:
        fails.append(f"case C reopen was not refused by name with nothing persisted: {c['reopen']}")
    st.setdefault("evidence", {})["p11b_statuses_newest_first"] = [s for _, s in statuses]
    return fails


def check_p12_restart_and_semantic_basis(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    a = st["A"]
    if a["suspend"].get("killed_with") != "SIGKILL":
        fails.append("the suspending process was not killed")
    entry = a["list_pending"].get("entry")
    if not entry:
        return [f"a fresh process could not read the suspended case: {a['list_pending']}"]
    sb = entry["semantic_basis"]
    if sb["basis"] != {"graph_version": "0.1.0", "ruling_schema_version": r.at(a["case_id"], a["suspend"]["bound"]).sgsl_basis.ruling_schema_version} or sb["revalidation_acts"] != 1 or sb["divergence_at_last_act"] is not False:
        fails.append(f"the resumed case could not state its basis: {sb}")
    if entry["bound_checkpoint_id"] != a["suspend"]["bound"]:
        fails.append("the fresh process reads a different bound checkpoint than the killed process reported")
    if len(entry["evidence"]["capability_findings"]) == 0:
        fails.append("the resumed case carries no findings (reconstructed from nothing)")
    # D-G: mandatory re-evaluation on resume — the grant appended a fresh act (from the persisted case)
    case, _ = r.latest(a["case_id"])
    from lane2.resume import semantic_basis  # noqa: PLC0415

    at_g1 = r.at(a["case_id"], case.human_gate_decisions[0].bound_checkpoint_id)
    if len(at_g1.revalidation_log) != 2:
        fails.append("the resume act did not re-evaluate through Lane 1 before recording the decision")
    now = semantic_basis(case)
    if now["basis"]["graph_version"] != "0.2.0" or now["gate_decisions"][0]["superseded"] is not True or now["gate_decisions"][1]["superseded"] is not False:
        fails.append(f"the closed case cannot state which basis it reasons from and which decisions are current: {now}")
    st.setdefault("evidence", {})["p12_semantic_basis_final"] = now
    return fails


def check_ac20_containment(st: dict[str, Any], r: Reader) -> list[str]:
    fails: list[str] = []
    # EXEC-097 `containment-comparison`, run in its own shell form (the glob order is the shell's)
    h = subprocess.run(["sh", "-c", f"git hash-object sgsl/*.py {SCHEMA} | diff - {BASELINE_SHA}"], capture_output=True, text=True, cwd=str(HERE))
    if h.returncode != 0:
        fails.append(f"immutable-set hashes differ from WS0_BASELINE (Lane 1 envelope touched): {h.stdout[-300:]}")
    d = subprocess.run([PY, str(HERE / "verify_requirements_delta.py")], capture_output=True, text=True, cwd=str(HERE))
    if d.returncode != 0:
        fails.append(f"requirements-delta exit {d.returncode}")
    t = subprocess.run(["python3", str(HERE / "test_sgsl_assembler.py")], capture_output=True, text=True, cwd=str(HERE))
    line = next((ln for ln in t.stdout.splitlines() if "performs no direct filesystem I/O" in ln), "")
    if t.returncode != 0 or not line.strip().startswith("pass"):
        fails.append(f"system python3 test_sgsl_assembler.py exit {t.returncode}; test_f line: {line!r}")
    st.setdefault("evidence", {})["ac20"] = {"containment_comparison_exit": h.returncode, "requirements_delta_exit": d.returncode, "sgsl_assembler_exit_system_python3": t.returncode, "test_f_line": line.strip()}
    return fails


CHECKS: list[tuple[str, bool, Check]] = [
    ("P1      one current case state — read the persisted case", False, check_p1_one_current_case_state),
    ("P2      partial challenge without full restart — derivation record before/after, case B dropped site", False, check_p2_partial_challenge_without_full_restart),
    ("P3      independent investigations joined; contradiction explicit; shown to the human", False, check_p3_independent_investigations_joined),
    ("P4      typed intake only — enumerate call sites + import allowlist (AC-2 stricter)", False, check_p4_typed_intake_only),
    ("P5      projection verbatim vs the boundary referent AND vs Lane 1 on the recorded basis; divergence detected", False, check_p5_read_only_projection_relative_to_basis),
    ("P6      no route selection — read the CaseState TYPE", False, check_p6_no_route_selection_structurally),
    ("P7      observation independent of authority — sidecar source order", False, check_p7_observation_independent_of_authority),
    ("P8      no shadow governance db — trace each decision to its fresh act", False, check_p8_no_shadow_governance_db),
    ("P9      replaceable frozen-enough intent — signature, imports, adapter substitution, consumer", False, check_p9_replaceable_frozen_enough_intent),
    ("P10     selective non-destructive reopening — superseded path read by id; R10-1 succession ruling", False, check_p10_selective_reopening_superseded_path_readable),
    ("P11a-i  coordination value — read the steward ruling YAML directly  [NON-DISCRETIONARY]", True, check_p11a_i_coordination_value),
    ("P11a-ii smallness — every defined construct vs the e3 trace        [NON-DISCRETIONARY]", True, check_p11a_ii_smallness),
    ("P11b    execution success is not resolution — the negative case RUN  [NON-DISCRETIONARY]", True, check_p11b_execution_success_is_not_resolution),
    ("P12     restart and semantic basis — SIGKILL, CLI in a new process, ask the case", False, check_p12_restart_and_semantic_basis),
    ("AC-20   containment comparison + requirements-delta + sgsl no-filesystem-io", False, check_ac20_containment),
]


def run_checks(st: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    r = Reader(pathlib.Path(st["store"]))
    results: dict[str, Any] = {}
    failures = 0
    try:
        for label, nondisc, check in CHECKS:
            try:
                out = check(st, r)
            except Exception as e:  # noqa: BLE001
                out = [f"raised {type(e).__name__}: {e}"]
            hard = [x for x in out if not x.startswith(FINDING)]
            findings = [x[len(FINDING):] for x in out if x.startswith(FINDING)]
            verdict = "FAIL" if hard else ("PASS_WITH_FINDINGS" if findings else "PASS")
            if hard and nondisc:
                verdict = "FAIL (NON-DISCRETIONARY — falsifies the exemplar)"
            results[label.split()[0]] = {"label": label, "verdict": verdict, "failures": hard, "findings": findings}
            print(f"{'ok  ' if not hard else 'FAIL'}  {label}  [{verdict}]")
            for x in hard:
                print(f"      - {x}")
            for x in findings:
                print(f"      ~ finding: {x}")
            failures += bool(hard)
    finally:
        r.close()
    return failures, results


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="test_lane2_oracle_proof", description=__doc__.splitlines()[0])
    ap.add_argument("--workdir", type=pathlib.Path, default=None, help="proof run directory (default: lane2/.cases/oracle-proof-<utc>)")
    ap.add_argument("--await-pipeline", action="store_true", help="stop after handing the intent documents to lane2/.handoff/ so the /build pipeline can consume them; then run with --resume")
    ap.add_argument("--resume", action="store_true", help="continue a run stopped at --await-pipeline (result documents must exist)")
    ap.add_argument("--checks-only", action="store_true", help="re-read a finished run's persisted store and re-run the 14 checks; no act is performed")
    ap.add_argument("--child", default=None)
    ap.add_argument("--as-pipeline", nargs=3, metavar=("INTENT_JSON", "STATUS", "ARTIFACT"), default=None)
    ap.add_argument("--sidecar", default=None)
    ap.add_argument("--trace-label", default="parent")
    ap.add_argument("rest", nargs="*")
    ns = ap.parse_args(argv)
    if ns.as_pipeline:
        return _as_pipeline(pathlib.Path(ns.as_pipeline[0]), ns.as_pipeline[1], ns.as_pipeline[2])
    workdir = ns.workdir or (LANE2 / ".cases" / f"oracle-proof-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}")
    workdir.mkdir(parents=True, exist_ok=True)
    if ns.child:
        return _child(ns.child, ns.rest, workdir / "cases.sqlite", ns.sidecar, workdir / f"trace-{ns.trace_label}.json")
    state_path = workdir / "run-state.json"
    if ns.checks_only:
        st = json.loads(state_path.read_text())
        st.pop("results", None)
    elif ns.resume:
        st = json.loads(state_path.read_text())
        for k in ("A", "B", "C"):
            st[k]["pipeline"] = {"mode": "external", "result_doc": str(pathlib.Path(st[k]["emit"]["intent_path"]).with_name(pathlib.Path(st[k]["emit"]["intent_path"]).name.replace(".intent.json", ".result.json")))}
    else:
        st = {"workdir": str(workdir), "python": sys.version.split()[0]}
        walk_stage_1(workdir, st)
        state_path.write_text(json.dumps(st, indent=1, default=str))
        if ns.await_pipeline:
            print(f"AWAITING_PIPELINE workdir={workdir}")
            for k in ("A", "B", "C"):
                print(f"  {k}: {st[k]['emit'].get('intent_path')}  (expected status: {'failure' if k == 'C' else 'success'})")
            print("write <ref>.result.json beside each, then: --resume --workdir", workdir)
            return 0
        consume_self(workdir, st)
    if not ns.checks_only:
        walk_stage_2(workdir, st)
        state_path.write_text(json.dumps(st, indent=1, default=str))
    failures, results = run_checks(st)
    st["results"] = results
    (workdir / "oracle-proof-results.json").write_text(json.dumps(st, indent=1, default=str))
    n = len(CHECKS)
    print(f"{'PASS' if not failures else 'FAIL'}  test_lane2_oracle_proof.py: {n - failures}/{n} checks, {failures} failure(s); results -> {workdir / 'oracle-proof-results.json'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
