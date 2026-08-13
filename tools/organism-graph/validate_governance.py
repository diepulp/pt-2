#!/usr/bin/env python3
"""validate_governance.py — the C5 NAMED owner of every governance validation.

EXEC-094 WS5. Governed by SEC-NOTE-ORG-GRAPH-RETROFIT (C2/C5/C6/C9), PRD-094
AC-3/AC-4/AC-9, and ADR-064/ADR-065.

╔══════════════════════════════════════════════════════════════════════════════╗
║ SCOPE BOUND — AC-9 / DA P1-3. THIS MODULE VALIDATES EXACTLY ONE EXEMPLAR.    ║
╚══════════════════════════════════════════════════════════════════════════════╝

It validates the `e3` governance binding for `meaning-accrual-basis` and rulings
emitted about it. It is NOT a general governance validator and MUST NOT be
generalized into one: a multi-fracture / multi-edge validator is FIB §13-deferred
and requires a ratified directive after the WS8 efficacy review. `assert_exemplar_scope()`
refuses any other edge at runtime, so the bound is enforced in code and not only
in this docstring. If a future caller needs another edge, the correct response is
to open the §13 gate — not to loosen this function.

WHY A SEPARATE MODULE (C5). The SEC-NOTE requires the component owning the new
governance validations to be NAMED, because "security controls must not rest on a
validator of ambiguous ownership or existence." DEC-094-2 names this module. It is
called from exactly two sites — `validate_graph.py` (graph side) and
`steward_report.py` (ruling side) — and owns the rules in ONE place. Duplicating a
rule into a second enforcement site would reproduce `inv-one-theo-authority`'s own
failure mode (owner declared AND subordinated) inside the harness built to detect
it. In particular `next_artifact` CARDINALITY lives here and deliberately NOT in
the ruling schema.

THE THREE RESULT CHANNELS ARE NOT INTERCHANGEABLE.

  errors                    Fail-closed. A malformed binding HALTS the ruling; it
                            never degrades to a gap or a guess (C5).
  human_decision_triggers   Mechanically-detected conditions the SEC-NOTE routes
                            to a human rather than failing on (C2 predicate 5).
  review_obligations        Predicates that are NOT mechanically decidable at all
                            (C2 predicate 4). These are recorded and routed to the
                            WS8 human review. They are NEVER counted as satisfied,
                            and they deliberately do NOT set
                            `human_decision_required` — firing that boolean on
                            every run would silently undo ADR-064 Decision item
                            3's narrowing and make the escalation meaningless.

Collapsing these three into one "did it pass" boolean is the false-control
recursion SEC T2 warns about: it would let an unprovable predicate read as proven.

WHAT THIS MODULE DOES NOT DO. It never resolves an authority question, never
ranks a competing site, never decides which SDLC route to take, and never
converts an observation into a decision (ADR-065). It reports.

NOTE ON IMPORTS. This module imports NOTHING from `validate_graph.py`, which
imports it — the paths below are derived independently to keep the dependency a
DAG rather than a cycle.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    print("FATAL: pyyaml not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

# Derived independently of validate_graph.py (see NOTE ON IMPORTS above).
REPO_ROOT = Path(__file__).resolve().parents[2]
HARNESS_DIR = REPO_ROOT / "docs/00-vision/agentic-loop/agentic-harness"
DELIVERABLES_DIR = HARNESS_DIR / "40-deliverables"
SIDECAR_PATH = DELIVERABLES_DIR / "D3LT-ORGANISM-GRAPH-v0.yaml"
RULING_SCHEMA_PATH = DELIVERABLES_DIR / "STEWARD-RULING-SCHEMA-v0.yaml"

# --- the ONE exemplar this module is bound to (AC-9) --------------------------
EXEMPLAR_EDGE_ID = "e3"
EXEMPLAR_MEANING = "meaning-accrual-basis"

# --- C9 acceptance oracles, pinned by PATH here and by DIGEST at validation ---
# The RCA is the ratified finding every governance fact is sourced from. The
# diagnosis is a CORROBORATING oracle only — it is deliberately NOT subject to
# C2's authority-type test, because nothing in the binding cites it as authority.
ORACLE_RCA_PATH = REPO_ROOT / "docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md"
ORACLE_BASE_PATH = REPO_ROOT / "docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md"

# --- C6: recognized contract versions -----------------------------------------
# The SEC-NOTE requires rejecting "incompatible OR UNRECOGNIZED combinations".
# An unknown version is rejected rather than assumed forward-compatible.
RECOGNIZED_RULING_SCHEMA_VERSIONS = frozenset({"0.1.0"})

# --- C2 predicate 3: allowed authority types ----------------------------------
AUTHORITY_ADR = "adr"
AUTHORITY_RATIFIED_INVESTIGATION = "ratified_investigation"
AUTHORITY_ACCEPTED_REVIEW = "accepted_review"
ALLOWED_AUTHORITY_TYPES = (
    AUTHORITY_ADR,
    AUTHORITY_RATIFIED_INVESTIGATION,
    AUTHORITY_ACCEPTED_REVIEW,
)

SENTINEL = "requires_skill_judgment"

_HEX40 = re.compile(r"^[0-9a-f]{40}$")
_HEX64 = re.compile(r"^[0-9a-f]{64}$")
_LINE_ANCHOR = re.compile(r"^(\d+)(?:-(\d+))?$")


class GovernanceReport:
    """Three separate channels — see the module docstring on why they must not
    be collapsed into one pass/fail."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.human_decision_triggers: list[str] = []
        self.review_obligations: list[str] = []
        self.notes: list[str] = []

    def err(self, control: str, msg: str) -> None:
        self.errors.append(f"[{control}] {msg}")

    def escalate(self, control: str, msg: str) -> None:
        self.human_decision_triggers.append(f"[{control}] {msg}")

    def owe_review(self, control: str, msg: str) -> None:
        self.review_obligations.append(f"[{control}] {msg}")

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    def extend(self, other: "GovernanceReport") -> None:
        self.errors.extend(other.errors)
        self.human_decision_triggers.extend(other.human_decision_triggers)
        self.review_obligations.extend(other.review_obligations)
        self.notes.extend(other.notes)

    @property
    def ok(self) -> bool:
        """Fail-closed status ONLY. Deliberately ignores the other two channels:
        an outstanding review obligation is not a validation failure, and a
        human-decision trigger routes to a human rather than halting."""
        return not self.errors


# ──────────────────────────── scope enforcement ──────────────────────────────

class GovernanceScopeError(RuntimeError):
    """Raised when this validator is pointed at anything but the one exemplar."""


def assert_exemplar_scope(edge_id: str, meaning: str | None = None) -> None:
    """AC-9 enforced in CODE, not only in prose.

    A general or multi-fracture governance validator is FIB §13-deferred. This
    refusal is the mechanical form of that deferral: widening the validator
    requires a ratified directive, not an edit to this guard.
    """
    if edge_id != EXEMPLAR_EDGE_ID:
        raise GovernanceScopeError(
            f"validate_governance is SCOPE-BOUND to edge {EXEMPLAR_EDGE_ID!r} "
            f"(meaning {EXEMPLAR_MEANING!r}); refusing edge {edge_id!r}. A general "
            f"multi-fracture validator is FIB §13-deferred (AC-9) and requires a "
            f"ratified directive after the WS8 efficacy review — not a code change here."
        )
    if meaning is not None and meaning != EXEMPLAR_MEANING:
        raise GovernanceScopeError(
            f"validate_governance is SCOPE-BOUND to meaning {EXEMPLAR_MEANING!r}; "
            f"refusing {meaning!r} (AC-9, FIB §13)"
        )


# ──────────────────────────────── helpers ────────────────────────────────────

def blob_sha(path: Path) -> str | None:
    """Read-only `git hash-object`. Returns None when it cannot be computed —
    the caller decides whether that is an error, so this helper never guesses."""
    if not path.is_file():
        return None
    proc = subprocess.run(
        ["git", "hash-object", str(path)], cwd=REPO_ROOT, capture_output=True, text=True
    )
    sha = proc.stdout.strip()
    return sha if proc.returncode == 0 and _HEX40.match(sha) else None


def governance_binding_sha(binding: dict) -> str:
    """DEC-094-3 — SHA-256 over the canonical serialization of the extracted
    binding. MUST stay byte-identical to steward_report.compute_governance_binding_sha;
    the two are cross-checked by `check_digest_algorithm_agreement`, so a silent
    divergence between emitter and validator is caught rather than assumed away."""
    canonical = yaml.safe_dump(
        binding, sort_keys=True, default_flow_style=False, allow_unicode=True
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def classify_authority_artifact(rel_path: str) -> str | None:
    """C2 predicate 3 — is the cited artifact an ALLOWED authority type?

    Returns the type, or None when the artifact is not an admissible authority.
    Classification is by location + content, never by the citation's own claim
    about itself: a binding asserting `source_type: adr` for a scratch file must
    not thereby make it one.
    """
    path = REPO_ROOT / rel_path
    if not path.is_file():
        return None
    posix = Path(rel_path).as_posix()

    if posix.startswith("docs/80-adrs/") and re.search(r"ADR-\d+", posix):
        return AUTHORITY_ADR

    if posix.startswith("docs/"):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        # A ratified investigation is one that CARRIES a ratification record.
        # Absent that, an investigation is a document, not an authority.
        if re.search(r"ratification\s+record", text, re.IGNORECASE):
            return AUTHORITY_RATIFIED_INVESTIGATION
        if re.search(r"^status:\s*\"?accepted", text, re.IGNORECASE | re.MULTILINE):
            return AUTHORITY_ACCEPTED_REVIEW
    return None


def _anchor_resolves(path: Path, anchor: str) -> tuple[bool, str]:
    """A line-range anchor must actually exist in the file. A citation pointing
    past EOF resolves as a PATH but not as EVIDENCE, and the difference matters:
    'the file exists' is a much weaker claim than 'these lines exist'."""
    m = _LINE_ANCHOR.match(str(anchor).strip())
    if not m:
        return True, "non-numeric anchor (section heading) — not line-checkable"
    start = int(m.group(1))
    end = int(m.group(2) or m.group(1))
    try:
        total = sum(1 for _ in path.open("r", encoding="utf-8", errors="replace"))
    except OSError as exc:
        return False, f"unreadable: {exc}"
    if start < 1 or end < start:
        return False, f"malformed line range {anchor!r}"
    if end > total:
        return False, f"line range {anchor!r} exceeds file length ({total} lines)"
    return True, ""


def _check_authority_citation(
    rep: GovernanceReport, where: str, block: dict, expect_ratification: bool = True
) -> None:
    """C2 predicates 1, 2, 3 (mechanical, fail-closed) and 5 (escalating)."""
    # C2.1 — present.
    path_str = block.get("path")
    if not path_str:
        rep.err("C2.1", f"{where}: provenance path is absent")
        return
    # C2.2 — resolves.
    path = REPO_ROOT / path_str
    if not path.is_file():
        rep.err("C2.2", f"{where}: cited path does not resolve: {path_str}")
        return
    # C2.3 — allowed authority type.
    kind = classify_authority_artifact(path_str)
    if kind is None:
        rep.err(
            "C2.3",
            f"{where}: {path_str} is not an allowed authority type "
            f"({', '.join(ALLOWED_AUTHORITY_TYPES)}) — an unratified document is "
            f"not an authority",
        )
        return
    rep.note(f"{where}: authority type = {kind}")

    # C2.5 — required human ratification is RECORDED. For a ratified investigation
    # this is already established: `classify_authority_artifact` only returns that
    # type when a ratification record is present, so reaching here IS the check.
    # For an ADR, ratification IS its own status line, and its checkable form is
    # `check_lifecycle_normalization` (DA VER-4) rather than anything here.

    # C2.4 — does the cited section actually SUPPORT the normalized claim? Not
    # mechanically decidable. Recorded as an obligation, never as a pass.
    anchor = block.get("anchor")
    rep.owe_review(
        "C2.4",
        f"{where}: human must confirm {path_str}#{anchor} SUPPORTS the normalized "
        f"claim (semantic support cannot be mechanically established)",
    )


def _check_code_evidence_citation(rep: GovernanceReport, where: str, block: dict) -> None:
    """Code evidence is a different species from authority citation.

    DA VER-5: an ADR proves a DECISION, never that code implements it. So a code
    evidence path must resolve AND must NOT be an authority artifact — citing an
    ADR as proof of implementation is precisely the confusion this exemplar exists
    to surface, and it would otherwise read as a well-cited posture.
    """
    path_str = block.get("path")
    if not path_str:
        rep.err("C2.1", f"{where}: evidence path is absent")
        return
    path = REPO_ROOT / path_str
    if not path.is_file():
        rep.err("C2.2", f"{where}: evidence path does not resolve: {path_str}")
        return
    if classify_authority_artifact(path_str) == AUTHORITY_ADR:
        rep.err(
            "C2.3",
            f"{where}: {path_str} is an ADR cited as CODE evidence — an ADR proves a "
            f"decision, never that code implements it (DA VER-5)",
        )
        return
    anchor = block.get("anchor")
    if anchor is not None:
        ok, why = _anchor_resolves(path, anchor)
        if not ok:
            rep.err("C2.2", f"{where}: evidence anchor does not resolve — {why}")


# Lifecycle strength ordering. Only used to name a violation precisely — a
# rounding UP is a materially different (and worse) defect than a mislabel,
# because it asserts an authority the source withholds from itself.
_LIFECYCLE_STRENGTH = {
    "rejected": 0,
    "superseded": 0,
    "proposed": 1,
    "approved_conditional": 2,
    "accepted": 3,
}


def normalize_lifecycle(verbatim: str) -> str | None:
    """Derive the lifecycle a source's OWN status words support.

    Returns None when the words are genuinely ambiguous — in which case the
    normalization is escalated to a human rather than guessed. Guessing here
    would be the prose-inference the exemplar exists to forbid (FIB §5.1).
    """
    low = " ".join(str(verbatim).lower().split())
    if "supersede" in low:
        return "superseded"
    if low.startswith("rejected") or "rejected" in low.split():
        return "rejected"
    # Order matters: "Approved (conditional …)" must not match a bare "approved".
    if "conditional" in low and "approved" in low:
        return "approved_conditional"
    if low.startswith("accepted"):
        return "accepted"
    if low.startswith("proposed"):
        return "proposed"
    return None


def check_lifecycle_normalization(
    declared: str | None, verbatim: str | None, where: str
) -> GovernanceReport:
    """C2.5 / DA VER-4 — the lifecycle must be a FAITHFUL normalization of the
    source's own status, never rounded UP to a stronger status than the source
    states.

    A substring probe ("does the verbatim text appear in the file?") is NOT
    sufficient and was the first version of this check: the word "Accepted"
    occurs inside ADR-039's own Approval Condition forbidding advancement to
    Accepted, so a rounded-up binding passed it. The predicate has to compare the
    DECLARED value against the value the source's words actually support.

    This is the concrete form of the mutation Phase 1 recorded as accepted-but-
    uncaught by the WS1 schema gate; catching it is a WS5 obligation.
    """
    rep = GovernanceReport()
    if not verbatim:
        rep.escalate("C2.5", f"{where}: no verbatim_status recorded — normalization unverifiable")
        return rep
    derived = normalize_lifecycle(verbatim)
    if derived is None:
        rep.escalate(
            "C2.5",
            f"{where}: verbatim_status {verbatim.strip()!r} does not map unambiguously to a "
            f"lifecycle — a human must establish the normalization rather than the "
            f"validator guessing it",
        )
        return rep
    if derived != declared:
        rounded_up = _LIFECYCLE_STRENGTH.get(declared, -1) > _LIFECYCLE_STRENGTH.get(derived, -1)
        detail = (
            "ROUNDED UP — the binding asserts a status the source explicitly withholds "
            "from itself (DA VER-4)"
            if rounded_up
            else "does not match the source's own words"
        )
        rep.err(
            "C2.5",
            f"{where}: lifecycle {declared!r} {detail}; verbatim_status "
            f"{verbatim.strip()!r} supports {derived!r}",
        )
    else:
        rep.note(f"{where}: lifecycle {declared!r} is a faithful normalization of its source")
    return rep


# ─────────────────────────── graph-side validation ───────────────────────────

def validate_graph_governance(doc: dict) -> GovernanceReport:
    """Graph-side entry point, called from `validate_graph.py`.

    Validates the `e3` governance binding IF ONE IS PRESENT.

    Absence is deliberately NOT an error here. `governance_binding` is optional in
    `organism.schema.json`, and documents that legitimately lack it — the negative
    test fixture, any pre-WS1 mirror — must not fail for a reason unrelated to what
    they are testing. Making them fail here would be a DA CONS-4 violation: a
    fixture that exits non-zero for the wrong reason proves nothing. The real
    graph's binding is guaranteed present by `steward_report.py`, which fails
    closed without it (WS4, verified), and by the WS6 fixtures.
    """
    rep = GovernanceReport()
    if not isinstance(doc, dict):
        return rep

    edges = doc.get("edges") or []
    binding = None
    for e in edges:
        if e.get("id") == EXEMPLAR_EDGE_ID:
            binding = e.get("governance_binding")
            break
    if not binding:
        rep.note(
            f"no governance_binding on {EXEMPLAR_EDGE_ID} — governance validation skipped "
            f"(the block is schema-optional; see this function's docstring)"
        )
        return rep

    assert_exemplar_scope(EXEMPLAR_EDGE_ID, binding.get("meaning"))

    # --- C2 over every citation in the binding -------------------------------
    for i, g in enumerate(binding.get("governed_by") or []):
        _check_authority_citation(rep, f"governed_by[{i}]", g)

    db = binding.get("decision_binding") or {}
    lifecycle_source = db.get("lifecycle_source") or {}
    _check_authority_citation(rep, "decision_binding.lifecycle_source", lifecycle_source)

    # C2.5 / DA VER-4 — the lifecycle must be faithfully normalized from the
    # source's own status. TWO predicates, both required:
    #   (i)  the verbatim status the binding claims to quote must actually appear
    #        in the cited file — otherwise the quote is unverifiable;
    #   (ii) the declared lifecycle must be what those words support — otherwise
    #        a truthful quote can still front a rounded-up claim.
    # (i) alone is insufficient and was the first version of this check; see
    # check_lifecycle_normalization.
    verbatim = lifecycle_source.get("verbatim_status")
    src_path_str = lifecycle_source.get("path")
    if verbatim and src_path_str:
        src_path = REPO_ROOT / src_path_str
        if src_path.is_file():
            text = src_path.read_text(encoding="utf-8", errors="replace")
            if verbatim.strip() not in text:
                rep.err(
                    "C2.5",
                    f"decision_binding.lifecycle_source: verbatim_status "
                    f"{verbatim.strip()!r} does not appear in {src_path_str} — the "
                    f"lifecycle normalization is unverifiable against its own source",
                )
    rep.extend(
        check_lifecycle_normalization(
            db.get("lifecycle"), verbatim, "decision_binding.lifecycle"
        )
    )

    for i, p in enumerate(db.get("implementation_posture") or []):
        _check_code_evidence_citation(
            rep, f"implementation_posture[{i}].evidence", p.get("evidence") or {}
        )
        observed_by = p.get("observed_by") or {}
        if observed_by:
            _check_authority_citation(rep, f"implementation_posture[{i}].observed_by", observed_by)
        # ADR-065 — an observation status must come from a ratified finding.
        if p.get("observation_status") == "ratified" and not observed_by.get("ratification_record"):
            rep.escalate(
                "C2.5",
                f"implementation_posture[{i}]: observation_status is 'ratified' but no "
                f"ratification_record is cited — a human must confirm the ratification",
            )

    for inv in binding.get("control_coverage") or []:
        iid = inv.get("invariant_id")
        _check_authority_citation(rep, f"control_coverage[{iid}].gap_source", inv.get("gap_source") or {})
        for j, b in enumerate(inv.get("bound_evidence") or []):
            _check_authority_citation(rep, f"control_coverage[{iid}].bound_evidence[{j}]", b)
        # SEC T2 — the vocabulary has no "controlled"/"satisfied" value. A binding
        # that invented one would be claiming a control it has not demonstrated.
        if not inv.get("control_gaps"):
            rep.err(
                "SEC-T2",
                f"control_coverage[{iid}]: zero control_gaps would be the first "
                f"'controlled' claim in the vocabulary; v0 asserts no invariant is "
                f"controlled and binding-present is not binding-correct (FIB §4)",
            )

    # --- authority site: C2 + AC-3 -------------------------------------------
    site = binding.get("authority_site") or {}
    _check_authority_citation(rep, "authority_site.provenance", site.get("provenance") or {})
    for i, c in enumerate(site.get("observed_competing_sites") or []):
        _check_code_evidence_citation(
            rep, f"authority_site.observed_competing_sites[{i}].evidence", c.get("evidence") or {}
        )
    rep.extend(check_ac3_authority_pin(site))

    return rep


def _ratified_by_path(ratified_by: object) -> str | None:
    """Extract the repo-relative authority path from EITHER shape of `ratified_by`.

    The graph and the ruling carry this field in deliberately different shapes,
    and ONE implementation of AC-3 serves both (C5, `_facts_to_site`):

      graph   organism.schema.json authority_site_facts.ratified_by — an OBJECT
              {decision_id, source_type, path, anchor}
      ruling  STEWARD-RULING-SCHEMA-v0.yaml (ratified at WS3) — the flattened
              `path#anchor` STRING every other ruling provenance field uses

    Reading only the string shape was FIND-094-C: the object form fell through to
    `str(dict)`, never resolved as a path, and so DEC-094-6's lawful-lift path —
    the entire reason `ratified_by` exists — was unreachable from a SCHEMA-VALID
    binding. The branch stayed invisible because the real exemplar is
    contested/null and `check_ac3_authority_pin` returns early on a null site, so
    WS5's positive-direction gate never reached it. Found by the WS6 State-4
    fixture, which is the first artifact to supply a non-null authority.
    """
    if isinstance(ratified_by, dict):
        path = ratified_by.get("path")
        return str(path) if path else None
    if isinstance(ratified_by, str):
        return ratified_by.split("#", 1)[0] or None
    return None


def check_ac3_authority_pin(site: dict) -> GovernanceReport:
    """AC-3 / DEC-094-6 barrier 2 — the real-graph authority pin.

    A non-null `authoritative_site` is REJECTED unless a resolvable ratified
    authority artifact backs it. This is what keeps the State-4 test fixture
    exemplar-scoped: a fixture that leaks its ratified authority into the real
    graph fails here rather than quietly assigning an owner.

    The Steward never resolves an authority question (ADR-065). This predicate
    does not decide who the owner is; it refuses an owner asserted without one.
    """
    rep = GovernanceReport()
    authoritative_site = site.get("authoritative_site")
    if authoritative_site is None:
        rep.note("authoritative_site is null — authority unresolved, as ADR-065 expects")
        return rep

    ratified_by = site.get("ratified_by")
    if not ratified_by:
        rep.err(
            "AC-3",
            f"authoritative_site is {authoritative_site!r} but ratified_by is absent — "
            f"an authority site may not be asserted without a ratified authority artifact",
        )
        return rep
    rb_path = _ratified_by_path(ratified_by)
    kind = classify_authority_artifact(rb_path) if rb_path else None
    if kind is None:
        rep.err(
            "AC-3",
            f"authoritative_site is {authoritative_site!r} but ratified_by "
            f"{ratified_by!r} does not resolve to an allowed ratified authority artifact",
        )
    if site.get("authority_status") == "contested":
        rep.err(
            "AC-3",
            f"authority_status is 'contested' yet authoritative_site is non-null "
            f"({authoritative_site!r}) — contested authority has no site by definition",
        )
    return rep


# ────────────────────────── ruling-side validation ───────────────────────────

def check_digest_algorithm_agreement(binding: dict, emitted: str) -> GovernanceReport:
    """C6 — the emitter and this validator must compute the binding digest the
    SAME way. Recomputing here and comparing is what makes the digest evidence
    rather than decoration: a digest only the emitter can reproduce proves
    nothing about tampering."""
    rep = GovernanceReport()
    expected = governance_binding_sha(binding)
    if emitted != expected:
        rep.err(
            "C6",
            f"governance_binding_sha mismatch: ruling carries {emitted!r} but the "
            f"current e3 binding hashes to {expected!r} — the binding changed after "
            f"emission, or emitter and validator disagree on the canonical form",
        )
    return rep


def validate_ruling_governance(ruling: dict, binding: dict | None = None) -> GovernanceReport:
    """Ruling-side entry point, called from `steward_report.py`'s pre-emission
    self-validation. EXTENDS the WS4 ruling-schema check with the semantic layer;
    it does not replace it (schema validity is a separate, prior question).

    Covers C6 (digest compatibility), C9 (oracle pinning), AC-3 (authority pin on
    the ruling's own facts), and AC-4 (the single-route contract).
    """
    rep = GovernanceReport()

    facts = ruling.get("authority_site_facts") or {}
    assert_exemplar_scope(EXEMPLAR_EDGE_ID, facts.get("meaning"))

    if binding is None:
        binding = load_exemplar_binding()

    rep.extend(check_c6_digests(ruling, binding))
    rep.extend(check_c9_oracles(ruling))
    rep.extend(check_ac3_authority_pin(_facts_to_site(facts)))
    rep.extend(check_ac4_route_contract(ruling))

    # The escalation must not be silently dropped. If a mechanical trigger fired
    # but the ruling reports no human decision required, the C1 guarantee — that
    # a reasoning agent cannot skip the §11 escalation — has been defeated.
    if rep.human_decision_triggers and not ruling.get("human_decision_required"):
        rep.err(
            "C1",
            f"{len(rep.human_decision_triggers)} governance condition(s) route to a "
            f"human, but the ruling reports human_decision_required=false",
        )
    return rep


def _facts_to_site(facts: dict) -> dict:
    """Adapt the ruling's flat `authority_site_facts` to the shape
    `check_ac3_authority_pin` reads, so ONE implementation of AC-3 serves both
    the graph and the ruling side (C5: one rule, one owner)."""
    return {
        "authoritative_site": facts.get("authoritative_site"),
        "ratified_by": facts.get("ratified_by"),
        "authority_status": facts.get("authority_status"),
    }


def load_exemplar_binding() -> dict:
    """Read the current e3 binding off the real sidecar."""
    with SIDECAR_PATH.open("r", encoding="utf-8") as fh:
        doc = yaml.safe_load(fh)
    for e in doc.get("edges") or []:
        if e.get("id") == EXEMPLAR_EDGE_ID:
            return e.get("governance_binding") or {}
    return {}


def check_c6_digests(ruling: dict, binding: dict) -> GovernanceReport:
    """C6 — content-hash compatibility. Matching version LABELS do not prove
    compatibility; two edited files can carry the same label. Incompatible OR
    UNRECOGNIZED combinations are rejected."""
    rep = GovernanceReport()

    version = ruling.get("ruling_schema_version")
    if version not in RECOGNIZED_RULING_SCHEMA_VERSIONS:
        rep.err(
            "C6",
            f"ruling_schema_version {version!r} is not recognized "
            f"({sorted(RECOGNIZED_RULING_SCHEMA_VERSIONS)}) — an unknown contract "
            f"version is rejected, never assumed forward-compatible",
        )

    # Shape: the 40/64-hex split keeps a git blob SHA and a content digest from
    # ever being interchanged.
    for field, pattern, kind in (
        ("graph_artifact_sha", _HEX40, "40-hex git blob"),
        ("ruling_schema_sha", _HEX40, "40-hex git blob"),
        ("governance_binding_sha", _HEX64, "64-hex SHA-256"),
    ):
        value = ruling.get(field)
        if not isinstance(value, str) or not pattern.match(value):
            rep.err("C6", f"{field} is absent or not a {kind}: {value!r}")

    # Live comparison — a recorded digest that no longer matches the artifact is
    # exactly the tamper-evidence C6 exists to provide.
    for field, path in (
        ("graph_artifact_sha", SIDECAR_PATH),
        ("ruling_schema_sha", RULING_SCHEMA_PATH),
    ):
        actual = blob_sha(path)
        if actual is None:
            rep.err("C6", f"cannot compute the current blob SHA of {path.name}")
        elif ruling.get(field) != actual:
            rep.err(
                "C6",
                f"{field} mismatch: ruling carries {ruling.get(field)!r} but "
                f"{path.name} currently hashes to {actual!r} — the artifact changed "
                f"after emission",
            )

    if binding:
        rep.extend(
            check_digest_algorithm_agreement(binding, ruling.get("governance_binding_sha"))
        )
    return rep


def check_c9_oracles(ruling: dict) -> GovernanceReport:
    """C9 — oracle integrity + revision pinning. Both acceptance oracles are
    pinned by exact path AND digest, independently, so the proof cannot silently
    reconcile against a moved target."""
    rep = GovernanceReport()
    for field, path in (
        ("oracle_rca_revision", ORACLE_RCA_PATH),
        ("oracle_base_revision", ORACLE_BASE_PATH),
    ):
        recorded = ruling.get(field)
        if not isinstance(recorded, str) or not _HEX40.match(recorded):
            rep.err("C9", f"{field} is absent or not a 40-hex git blob SHA: {recorded!r}")
            continue
        if not path.is_file():
            rep.err("C9", f"{field}: oracle path does not resolve: {path}")
            continue
        actual = blob_sha(path)
        if actual != recorded:
            rep.err(
                "C9",
                f"{field} mismatch: ruling pins {recorded!r} but {path.name} currently "
                f"hashes to {actual!r} — the oracle MOVED; the proof would be "
                f"reconciling against a different document than the one it cites",
            )
    # The human limb of C9: confirming the pinned revision is the INTENDED one is
    # a review act, not a hash comparison.
    rep.owe_review(
        "C9",
        "human must confirm the pinned oracle revisions are the intended versions "
        "(a matching digest proves the document is unchanged, not that it is the right one)",
    )
    return rep


def check_ac4_route_contract(ruling: dict) -> GovernanceReport:
    """AC-4 — the single-route contract. THIS MODULE IS ITS ONLY OWNER.

    Cardinality is deliberately not encoded in the ruling schema as well: two
    enforcement sites for one invariant is `inv-one-theo-authority`'s own failure
    mode, and reproducing it inside the harness built to detect it would be a
    self-refuting design (DEC-094-2).

    Enforces CARDINALITY (exactly one) and MEMBERSHIP (the selection is in the
    permitted set). It does NOT enforce WHICH member — those are independent axes,
    and the worker's route choice is judgment the graph must not preordain
    (FIB §10, DEC-094-7).
    """
    rep = GovernanceReport()
    permitted = ruling.get("permitted_sdlc_routes")
    if not isinstance(permitted, list) or not permitted:
        rep.err("AC-4", f"permitted_sdlc_routes is absent or empty: {permitted!r}")
        return rep

    selected = ruling.get("required_sdlc_artifact")
    if selected != SENTINEL:
        if selected not in permitted:
            rep.err(
                "AC-4",
                f"required_sdlc_artifact {selected!r} is not a member of the "
                f"mechanically-derived permitted_sdlc_routes {permitted!r} — the "
                f"worker selected a route the graph does not permit",
            )

    nxt = ruling.get("next_artifact")
    if nxt != SENTINEL:
        if not isinstance(nxt, list):
            rep.err("AC-4", f"next_artifact must be a single-member list, got {type(nxt).__name__}")
        elif len(nxt) != 1:
            rep.err(
                "AC-4",
                f"next_artifact must have EXACTLY ONE member (AC-4); got {len(nxt)}: {nxt!r}. "
                f"Enumerating the permitted set belongs in permitted_sdlc_routes, never here",
            )
        elif nxt[0] not in permitted:
            rep.err(
                "AC-4",
                f"next_artifact {nxt[0]!r} is not in permitted_sdlc_routes {permitted!r}",
            )
        elif selected != SENTINEL and nxt[0] != selected:
            rep.err(
                "AC-4",
                f"next_artifact {nxt[0]!r} disagrees with required_sdlc_artifact "
                f"{selected!r} — one handoff, stated once",
            )
    return rep


def format_report(rep: GovernanceReport) -> list[str]:
    """Render the three channels with their distinct meanings preserved."""
    out = [f"  ERROR   {e}" for e in rep.errors]
    out += [f"  HUMAN   {t}" for t in rep.human_decision_triggers]
    out += [f"  REVIEW  {o}" for o in rep.review_obligations]
    return out


if __name__ == "__main__":
    # Operator convenience: validate the real graph binding. NOT a gate — the
    # gates are validate_graph.py and steward_report.py, the two named call sites.
    with SIDECAR_PATH.open("r", encoding="utf-8") as fh:
        _doc = yaml.safe_load(fh)
    _rep = validate_graph_governance(_doc)
    for line in format_report(_rep):
        print(line)
    print(
        f"{'GREEN' if _rep.ok else 'RED'}: {len(_rep.errors)} error(s), "
        f"{len(_rep.human_decision_triggers)} human trigger(s), "
        f"{len(_rep.review_obligations)} standing review obligation(s)"
    )
    raise SystemExit(0 if _rep.ok else 1)
