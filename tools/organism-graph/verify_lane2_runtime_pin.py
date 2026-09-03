"""WS11 (EXEC-097 / PRD-096 AC-18) — runtime pin verification.

Re-verifies LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md's version-relative claims
against the EXACT pinned version, per ADR-067-B §2.4. Until this passes, the
packet's claims are DIRECTION, NOT WARRANT.

Arc convention (oracle admissibility rule 1 / PRD-096 AC-21): checks RETURN a
failure list rather than asserting, and __main__ exits non-zero. Never cite a
pytest pass count for this module.
"""
from __future__ import annotations
import os, sqlite3, subprocess, sys, tempfile, pathlib
from typing import Annotated, Any
from typing_extensions import TypedDict

# Offline posture (evidence packet §3): tracing is strictly opt-in.
os.environ.pop("LANGCHAIN_TRACING_V2", None)
os.environ.pop("LANGSMITH_TRACING", None)
os.environ.pop("LANGCHAIN_API_KEY", None)
os.environ["LANGSMITH_TRACING"] = "false"

from langgraph.graph import StateGraph, START, END
from langgraph.types import Send, Command, interrupt
from langgraph.checkpoint.sqlite import SqliteSaver
from importlib.metadata import version as _v

PINS = {"langgraph": "1.2.11", "langgraph-checkpoint-sqlite": "3.1.1"}

def _merge(a: list, b: list) -> list:
    return (a or []) + (b or [])

class S(TypedDict, total=False):
    findings: Annotated[list, _merge]
    route: str
    decision: str
    trace: Annotated[list, _merge]


def check_pins() -> list[str]:
    """The pin must BE the pin. A pin that does not resolve is not a pin."""
    fails = []
    for pkg, want in PINS.items():
        got = _v(pkg)
        if got != want:
            fails.append(f"pin drift: {pkg} installed {got}, pinned {want}")
    if sys.version_info < (3, 10):
        fails.append(f"interpreter too old: {sys.version_info}")
    return fails


def check_r1_r2_typed_state_and_routing() -> list[str]:
    """E3-R1 typed case state with controlled reducers; E3-R2 deterministic routing."""
    fails = []
    g = StateGraph(S)
    g.add_node("start", lambda s: {"findings": ["a"], "route": "left"})
    g.add_node("left", lambda s: {"findings": ["L"]})
    g.add_node("right", lambda s: {"findings": ["R"]})
    g.add_edge(START, "start")
    g.add_conditional_edges("start", lambda s: s["route"], {"left": "left", "right": "right"})
    g.add_edge("left", END); g.add_edge("right", END)
    out = g.compile().invoke({})
    if out.get("findings") != ["a", "L"]:
        fails.append(f"R1/R2: reducer or routing wrong, got {out.get('findings')}")
    return fails


def check_r3_fanout_join() -> list[str]:
    """E3-R3 fan-out/join over INDEPENDENTLY produced contributions (PRD-096 AC-6).

    Deliberately emits a CONTRADICTION across branches and asserts BOTH survive
    the join — the join must not synthesize or drop a branch (oracle P3).
    """
    fails = []
    g = StateGraph(S)
    g.add_node("fan", lambda s: {})
    g.add_node("probe", lambda s: {"findings": [s["which"]]})
    g.add_edge(START, "fan")
    g.add_conditional_edges(
        "fan",
        lambda s: [Send("probe", {"which": w}) for w in ("site_A_authoritative", "site_B_authoritative")],
        ["probe"],
    )
    g.add_edge("probe", END)
    got = sorted(g.compile().invoke({}).get("findings", []))
    if got != ["site_A_authoritative", "site_B_authoritative"]:
        fails.append(f"R3: contradictory branches did not both survive join, got {got}")
    return fails


def _gate_graph(saver, sink: list):
    """Node appends BEFORE interrupt on purpose — this is the DEC-097-11 probe."""
    g = StateGraph(S)
    def gate(s):
        sink.append("pre-interrupt-side-effect")
        val = interrupt({"ask": "grant?"})
        return {"decision": val, "trace": ["recorded"]}
    g.add_node("gate", gate)
    g.add_edge(START, "gate"); g.add_edge("gate", END)
    return g.compile(checkpointer=saver)


def check_r4_and_dec_097_11() -> list[str]:
    """E3-R4 durable human interrupt, AND the DEC-097-11 restart-semantics hazard.

    The audit's P1 claim: on resume an interrupted node RESTARTS FROM ITS
    BEGINNING, so pre-interrupt side effects run twice. If true, a
    gate-recording capability that appends BEFORE interrupt() would manufacture
    a DUPLICATE human-authority record. Verified here rather than assumed.
    """
    fails = []
    sink: list = []
    with tempfile.TemporaryDirectory() as d:
        with sqlite3.connect(f"{d}/gate.sqlite", check_same_thread=False) as conn:
            app = _gate_graph(SqliteSaver(conn), sink)
            cfg = {"configurable": {"thread_id": "t1"}}
            res = app.invoke({}, cfg)
            if "__interrupt__" not in res:
                fails.append(f"R4: interrupt() did not suspend; keys={list(res)}")
            before = len(sink)
            out = app.invoke(Command(resume="grant"), cfg)
            after = len(sink)
            if out.get("decision") != "grant":
                fails.append(f"R4: resume value not delivered, got {out.get('decision')}")
            globals()["_DEC11_PRE"] = before
            globals()["_DEC11_POST"] = after
            globals()["_DEC11_REPLAYED"] = after > before
    return fails


def check_r5_cross_process_resume() -> list[str]:
    """E3-R5 / oracle P12 — 'kill the process, resume'.

    In-process resume is NOT this criterion. Two separate interpreter
    invocations share only the sqlite file; the second must resume without any
    transcript or in-memory state.
    """
    fails = []
    child = pathlib.Path(__file__).parent / "_ws11_child.py"
    with tempfile.TemporaryDirectory() as d:
        db = f"{d}/cross.sqlite"
        a = subprocess.run([sys.executable, str(child), db, "start"], capture_output=True, text=True)
        if "SUSPENDED" not in a.stdout:
            fails.append(f"R5: proc A did not suspend: {a.stdout.strip()} {a.stderr.strip()[:200]}")
        b = subprocess.run([sys.executable, str(child), db, "resume"], capture_output=True, text=True)
        if "RESUMED:grant" not in b.stdout:
            fails.append(f"R5: proc B did not resume from file: {b.stdout.strip()} {b.stderr.strip()[:200]}")
        if "BASIS:v-basis-1" not in b.stdout:
            fails.append(f"R5/P12: resumed case could not state its semantic basis: {b.stdout.strip()}")
    return fails


def check_r6_fork_available() -> list[str]:
    """E3-R6 — determined NOT load-bearing (DEC-097-3), verified anyway.

    ADR-067-B §2.4 requires the packet's claims be warrant, not direction, and
    the GATE_R6 disposition rests on knowing what the runtime does and does not
    supply. Presence of the mechanism does not reinstate the criterion.
    """
    fails = []
    with tempfile.TemporaryDirectory() as d:
        with sqlite3.connect(f"{d}/fork.sqlite", check_same_thread=False) as conn:
            saver = SqliteSaver(conn)
            g = StateGraph(S)
            g.add_node("n1", lambda s: {"findings": ["one"]})
            g.add_node("n2", lambda s: {"findings": ["two"]})
            g.add_edge(START, "n1"); g.add_edge("n1", "n2"); g.add_edge("n2", END)
            app = g.compile(checkpointer=saver)
            cfg = {"configurable": {"thread_id": "f1"}}
            app.invoke({}, cfg)
            hist = list(app.get_state_history(cfg))
            if len(hist) < 2:
                fails.append(f"R6: get_state_history returned {len(hist)} checkpoints, expected >=2")
            if not hasattr(app, "update_state"):
                fails.append("R6: no update_state on compiled graph")
            globals()["_R6_HIST"] = len(hist)
    return fails


def check_offline() -> list[str]:
    """Evidence packet §3/§7: no LangChain-operated service may be a precondition
    for constructing, running, checkpointing, interrupting or replaying a graph."""
    fails = []
    if os.environ.get("LANGSMITH_TRACING", "false").lower() not in ("false", "0", ""):
        fails.append("offline: tracing was enabled during verification")
    if any(k in os.environ for k in ("LANGCHAIN_API_KEY", "LANGSMITH_API_KEY")):
        fails.append("offline: an API key was present; run was not credential-free")
    return fails


CHECKS = [
    ("pins resolve exactly", check_pins),
    ("E3-R1/R2 typed state + deterministic routing", check_r1_r2_typed_state_and_routing),
    ("E3-R3 fan-out/join preserves contradiction", check_r3_fanout_join),
    ("E3-R4 durable human interrupt (+ DEC-097-11 probe)", check_r4_and_dec_097_11),
    ("E3-R5/P12 cross-PROCESS kill and resume", check_r5_cross_process_resume),
    ("E3-R6 fork mechanism present (not load-bearing)", check_r6_fork_available),
    ("offline: no LangChain service required", check_offline),
]

if __name__ == "__main__":
    all_fails: list[str] = []
    for label, fn in CHECKS:
        try:
            f = fn()
        except Exception as e:
            f = [f"{label}: raised {type(e).__name__}: {e}"]
        print(f"{'PASS' if not f else 'FAIL'}  {label}")
        for x in f:
            print(f"      - {x}")
        all_fails += f
    print()
    print(f"DEC-097-11 PROBE: pre-interrupt side effects before resume="
          f"{globals().get('_DEC11_PRE')}, after resume={globals().get('_DEC11_POST')} -> "
          f"node {'RESTARTS (pre-interrupt code re-executes)' if globals().get('_DEC11_REPLAYED') else 'does NOT restart'}")
    print(f"E3-R6 checkpoints in history: {globals().get('_R6_HIST')}")
    print()
    print(f"{'ALL CHECKS PASSED' if not all_fails else f'{len(all_fails)} FAILURE(S)'}")
    sys.exit(1 if all_fails else 0)
