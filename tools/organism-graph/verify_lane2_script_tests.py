"""O-2 GATE INVARIANT — Lane 2 test modules must be able to REPORT FAILURE.

DEC-097-13. Runs FIRST inside `script-test`, before any module executes.

The demonstrated false green (verified 2026-09-03): a `test_lane2_*.py` written
in pytest idiom containing two FAILING assertions — one named "P6 falsified" —
EXITS 0 WITH NO OUTPUT under the canonical gate, because the module DEFINES its
test functions and NEVER CALLS THEM. The same file under pytest shows 2 failed.
That is the INVERSE of the known SGSL trap and more dangerous: RED under pytest,
GREEN under the AUTHORITATIVE gate.

DELIBERATELY NARROW (and it must stay that way):
  - inspects ONLY `tools/organism-graph/test_lane2_*.py`
  - stdlib `ast` only — O-1 forbids a new dependency
  - deterministic, no execution of the modules it inspects
NOT a repository-wide pytest policy, NOT a test taxonomy, NOT a plugin system,
NOT a general AST framework. Expanding it would itself be an O-5 "completeness"
falsifier.

Arc convention (AC-21 / oracle rule 1): checks RETURN a failure list; `__main__`
exits non-zero. Cite this module by name and EXIT CODE, never a pytest count.
"""
from __future__ import annotations
import ast, pathlib, sys

HERE = pathlib.Path(__file__).parent
PATTERN = "test_lane2_*.py"


def _main_block(tree: ast.Module) -> ast.If | None:
    """The `if __name__ == "__main__":` guard, if present."""
    for node in tree.body:
        if not isinstance(node, ast.If):
            continue
        t = node.test
        if (isinstance(t, ast.Compare) and isinstance(t.left, ast.Name)
                and t.left.id == "__name__"
                and any(isinstance(c, ast.Constant) and c.value == "__main__" for c in t.comparators)):
            return node
    return None


def _exit_calls(node: ast.AST) -> list[ast.Call]:
    out = []
    for n in ast.walk(node):
        if isinstance(n, ast.Call):
            f = n.func
            if (isinstance(f, ast.Attribute) and f.attr == "exit") or (isinstance(f, ast.Name) and f.id == "exit"):
                out.append(n)
    return out


def check_module(path: pathlib.Path) -> list[str]:
    fails: list[str] = []
    rel = path.name
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as e:
        return [f"{rel}: does not parse — {e}"]

    # (1) pytest must not be imported: it is absent from the venv, so an import
    #     here means the module was written for a runner the gate does not use.
    for n in ast.walk(tree):
        if isinstance(n, ast.Import) and any(a.name.split(".")[0] == "pytest" for a in n.names):
            fails.append(f"{rel}: imports pytest — inadmissible (AC-21); the venv has no pytest and the gate runs modules as scripts")
        if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] == "pytest":
            fails.append(f"{rel}: imports from pytest — inadmissible (AC-21)")

    # (2) it must have a __main__ block at all — this is the demonstrated false green.
    main = _main_block(tree)
    if main is None:
        fails.append(
            f"{rel}: NO `if __name__ == \"__main__\":` block — run as a script it would DEFINE its "
            f"checks and NEVER CALL THEM, exiting 0 with no output while its assertions fail. "
            f"This is the exact O-2 false green."
        )
    else:
        # (3) it must be able to exit non-zero.
        calls = _exit_calls(main)
        if not calls:
            fails.append(f"{rel}: `__main__` block never calls sys.exit — it cannot report failure to the gate")
        elif all(c.args and isinstance(c.args[0], ast.Constant) and c.args[0].value in (0, None) for c in calls):
            fails.append(f"{rel}: every sys.exit in `__main__` is an unconditional success — the module can never fail the gate")

    # (4) a check defined and never referenced is the pytest-idiom shape.
    defined = {n.name: n.lineno for n in tree.body
               if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and (n.name.startswith("test_") or n.name.startswith("check_"))}
    referenced = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    referenced |= {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    for name, lineno in sorted(defined.items(), key=lambda kv: kv[1]):
        if name not in referenced:
            fails.append(
                f"{rel}:{lineno}: `{name}` is defined but NEVER CALLED anywhere in the module — "
                f"running the file executes nothing. Add it to the module's CHECKS list."
            )
    return fails


def check_all() -> list[str]:
    mods = sorted(HERE.glob(PATTERN))
    if not mods:
        print(f"      (no {PATTERN} modules yet — nothing to guard; the runner's own found-check governs)")
        return []
    fails: list[str] = []
    for m in mods:
        f = check_module(m)
        print(f"      {'ok  ' if not f else 'BAD '} {m.name}")
        fails += f
    return fails


if __name__ == "__main__":
    f = check_all()
    print(f"{'PASS' if not f else 'FAIL'}  O-2 guard: Lane 2 test modules can report failure")
    for x in f:
        print(f"      - {x}")
    sys.exit(1 if f else 0)
