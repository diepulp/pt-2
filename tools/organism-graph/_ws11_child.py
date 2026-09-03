"""WS11 helper — a genuinely separate process for the E3-R5 / P12 check."""
import sqlite3, sys
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langgraph.checkpoint.sqlite import SqliteSaver

def _merge(a, b): return (a or []) + (b or [])
class S(TypedDict, total=False):
    basis: str
    decision: str
    trace: Annotated[list, _merge]

def build(saver):
    g = StateGraph(S)
    def gate(s):
        val = interrupt({"ask": "grant?"})
        return {"decision": val}
    g.add_node("intake", lambda s: {"basis": "v-basis-1", "trace": ["intake"]})
    g.add_node("gate", gate)
    g.add_edge(START, "intake"); g.add_edge("intake", "gate"); g.add_edge("gate", END)
    return g.compile(checkpointer=saver)

db, mode = sys.argv[1], sys.argv[2]
with sqlite3.connect(db, check_same_thread=False) as conn:
    app = build(SqliteSaver(conn))
    cfg = {"configurable": {"thread_id": "x"}}
    if mode == "start":
        r = app.invoke({}, cfg)
        print("SUSPENDED" if "__interrupt__" in r else f"NOT_SUSPENDED:{list(r)}")
    else:
        r = app.invoke(Command(resume="grant"), cfg)
        print(f"RESUMED:{r.get('decision')}")
        print(f"BASIS:{app.get_state(cfg).values.get('basis')}")
