"""Lane 2 coordination plane — Loyalty / RS→Loyalty `e3` exemplar.

PLACEMENT IS NOT NEGOTIABLE (SEC C8, AC-20, DEC-097-5). This package sits
OUTSIDE `sgsl/` because Lane 2 performs legitimate checkpoint filesystem I/O,
which DEC-096-13 forbids inside `sgsl/`. The guard
(`test_f_sgsl_package_performs_no_filesystem_io`) globs `sgsl/*.py` only, so
control C8 is satisfied STRUCTURALLY BY PLACEMENT rather than by convention.

Import posture: flat sibling imports (`import queries`), never dotted
`tools.organism_graph...` — the directory is spelled with a hyphen and Python
does not normalize `-` to `_`. Run out of `tools/organism-graph/` or set
`PYTHONPATH=tools/organism-graph`.
"""
from __future__ import annotations

__all__ = ["contract"]
