Report written to `docs/00-vision/agentic-loop/agentic-harness/90-status/SKILL-GRAPH-EFFICACY-EVALUATION-v0.md`. Here's the synthesis.

## Verdict: substantiated, not refuted — but the graph *confirmed* rather than *discovered*

**Did the ruling substantiate or refute the pre-graph claims?**
**Substantiated, refuted nothing.** The ruling passes the arc's own 4/4 acceptance predicates, and — critically — the **blind codebase agent independently confirmed the fractures are real**: theo formula duplicated across SQL and `lib/theo.ts`, four independent theo evaluation sites, ADR-039's `computed_theo_cents` materialized-but-unconsumed by the minting path, base accrual unwired to `loyalty_outbox`, a real/enforced live-vs-settled split, and a genuinely clean single-source ledger. So the whole chain rests on real code, not document assertions.

**Did the ruling surface new issues?**
**Substantively no.** It's a strict *subset* of a 68-claim investigation (15 + 21 fractures, 5 sibling hazards, 12 invariants) that already existed. Its one net-new signal is *topological* — `observed_sibling_hazards` mechanically flags five other constitutional edges (Finance→MTL, Player→Visit, etc.) that share `e3`'s null-recovery-owner gap. That's a system-wide pattern the loyalty-scoped humans structurally couldn't see — wide but shallow.

**Two problems the evaluation surfaced:**
1. **The confirmation is partly circular.** The graph is a *hand-transcription of the very diagnosis §5 it's validated against*. So the acceptance test measures transcription fidelity + skill judgment, **not independent derivation**. The graph didn't establish the fractures were real — it inherited that; the blind code agent is the only thing that actually proved it.
2. **The lossy compression drops the strongest fracture.** The code-confirmed fire — theo computed in four places / ADR-039 materialization ignored by the minting path (M1) — is **invisible in the ruling**, and `f-1.l_codes = [L-03, L-06, L-07]` mis-weights toward L-03 (balance aggregate), which the code agent found is the *cleanest* subsystem.

**Efficacy of the skill/graph introduction — split by job:**
| Job                        | Verdict                                                                                                                                                                                                                                                                |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Admission-control **gate** | **HIGH** — deterministic, fail-closed, SHA-pinned, `human_decision_required` mechanically forced on contested authority, containment lifted verbatim from §5, regex-proven to name no owner. This is the thesis ("v0 proves one ruling, not a platform") and it's met. |
| System-wide **lens**       | **MODEST** — the topological sibling-hazard signal.                                                                                                                                                                                                                    |
| **Discovery** engine       | **LOW / redundant** — found nothing new, dropped several code-confirmed S4 fractures.                                                                                                                                                                                  |

**Bottom line:** the introduction was worth it **as an identity-preserving gate over an already-completed investigation** — not as a fracture-finder. It should be scoped and sold as *admission control*. The first real test of the *discovery* claim would be a ruling produced against a graph fact the humans hadn't already written down — which the §16 gate should wait for.

One recommendation lands in the report: re-author `f-1` to cite the formula-fork / silent-zero / 5th-theo-path fractures (L-18/L-21/M1) that independent code verification ranks highest, and soften the L-03 balance emphasis.

Want me to (a) persist this evaluation conclusion to agent memory, and/or (b) draft the `f-1` re-authoring as a concrete graph-YAML patch? Note the graph edit would be a **mutation of a hand-authored constitutional artifact** — per the arc's own rules that's a human-gated step, so I'd produce it as a proposed diff for your review, not apply it.