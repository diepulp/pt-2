#!/usr/bin/env python3
"""Automated assurance (FIB §8.2): verify every `path:line` evidence anchor cited in the
arc's markdown resolves to an existing file and an in-range line in the worktree.
Read-only. Prints a summary and a per-file list of broken anchors. Exit 1 if any broken.
Usage: python3 check_anchors.py [--root <worktree>] [files...]  (default: all *.md under the arc)
"""
import re, sys, os, pathlib
ROOT = pathlib.Path("/home/diepulp/projects/pt-2/trees/feat/org-graph")
ARC = ROOT / "docs/00-vision/loyalty-canonization"
args = sys.argv[1:]
STRICT = "--strict" in args          # abbreviated anchors count as broken (terminal artifact)
args = [a for a in args if a != "--strict"]
TOP = ("app/","services/","lib/","hooks/","components/","supabase/","types/","docs/","tools/",
       "scripts/","tests/","e2e/",".claude/",".github/","public/","__tests__/")
if args and args[0] == "--root":
    ROOT = pathlib.Path(args[1]); args = args[2:]
files = [pathlib.Path(a) for a in args] or sorted(ARC.rglob("*.md"))
# path:line or path:line-line, path must contain a slash and a dot, no spaces
PAT = re.compile(r"`?((?:[A-Za-z0-9_.\-\[\]()@]+/)+[A-Za-z0-9_.\-\[\]()@]+\.[A-Za-z0-9]+):(\d+)(?:[-–](\d+))?`?")
total = broken = abbreviated = 0
report = {}
line_cache = {}
def nlines(p):
    if p not in line_cache:
        try:
            line_cache[p] = sum(1 for _ in open(p, "rb"))
        except OSError:
            line_cache[p] = None
    return line_cache[p]
for f in files:
    txt = f.read_text(errors="replace")
    for m in PAT.finditer(txt):
        rel, a, b = m.group(1), int(m.group(2)), m.group(3)
        if rel.startswith(("http", "www")):
            continue
        total += 1
        if not rel.startswith(TOP):
            # shorthand like `…/close/route.ts:46` after a full path earlier in the row
            if STRICT:
                broken += 1
                report.setdefault(str(f), []).append(f"{rel}:{a} -> ABBREVIATED (strict mode requires a rooted path)")
            else:
                abbreviated += 1
            continue
        p = ROOT / rel
        n = nlines(p) if p.exists() else None
        hi = int(b) if b else a
        if n is None or a < 1 or hi > n:
            broken += 1
            report.setdefault(str(f), []).append(
                f"{rel}:{a}{'-'+b if b else ''} -> " + ("MISSING FILE" if n is None else f"out of range (file has {n} lines)"))
print(f"anchors checked: {total}  broken: {broken}  abbreviated (unrooted, skipped{' - STRICT: counted broken' if STRICT else ''}): {abbreviated}  files scanned: {len(files)}")
for k, v in report.items():
    print(f"\n{k}")
    for item in v:
        print(f"  - {item}")
sys.exit(1 if broken else 0)
