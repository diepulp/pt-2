# HF-002 — Governance Gate Density and Assurance-Ceremony Overhead

**Status:** PRESERVED / NON-BLOCKING  
**Disposition:** Post-experiment harness improvement candidate  
**Observed during:** `e3` dual-swim-lane experiment Phase 0 preparation  
**Effect on current experiment:** None. Does not alter the frozen experimental variable, lane contract, oracle, or execution protocol.

## Finding

Phase 0 exposed a mismatch between **human-gate density** and **human-authority density**.

The current governance choreography requires separate human stops for artifacts such as:

- baseline-freeze certification;
- bounded pre-ADR reconnaissance;
- subsequent constitutional authority adjudication.

The first two activities primarily gather, preserve, and validate evidence. The third performs an actual human-only governance decision.

This suggests that the harness presently treats some **assurance activities** as though they were **authority transitions**.

The result is measurable overhead:

- additional model/tool execution devoted to governance-document upkeep;
- token and compute consumption before implementation begins;
- human interruption for mechanically derivable or externally verifiable facts;
- latency between evidence gathering and the actual authority-bearing decision;
- increased risk that maintenance of governance choreography becomes a second problem alongside the software problem.

## Working distinction

A future harness review should distinguish:

**Authority gates**  
Hard human stops where the machine must not decide, including:

- governance/constitutional decisions;
- scope expansion;
- irreversible or high-blast-radius actions;
- weakening or changing frozen acceptance criteria;
- graph mutation requiring ratification;
- unresolved architectural dispositions.

**Assurance gates**  
Confidence-producing activities that may be candidates for deterministic validation, independent machine evaluation, fail/retry behavior, or post-hoc audit, including:

- baseline capture;
- hashes and repository-state verification;
- required-field completeness;
- reconnaissance provenance;
- contract/FIB consistency;
- evidence-package validation;
- ordinary artifact conformance.

## Hypothesis for later review

The harness may preserve equivalent or stronger governance with fewer synchronous human interruptions if:

1. deterministic checks handle mechanically provable conditions;
2. independent evaluators handle artifact-quality and evidence-sufficiency checks;
3. executors are permitted to repair failed assurance checks automatically;
4. humans remain mandatory at genuine authority boundaries.

The desired outcome is **not reduced governance**.

It is **higher semantic density of governance**: fewer hard gates, with each remaining human gate protecting something that genuinely requires human authority.

## Experimental treatment

HF-002 is observational evidence only.

It MUST NOT:

- modify the current dual-swim-lane experiment;
- alter lane packets;
- relax existing experiment gates mid-run;
- change the frozen oracle;
- predetermine the Lane 3 outcome;
- trigger generalized harness implementation during the `e3` remediation.

The current experiment proceeds under its presently authorized governance model.

After completion, HF-002 should be evaluated alongside:

- human-intervention metrics;
- specification churn;
- governance/tooling token and compute cost where available;
- gates that changed a substantive decision;
- gates that only confirmed machine-derived facts;
- harness-friction observations from both lanes.

## Post-experiment question

> Which current human gates protect genuine authority boundaries, and which merely certify evidence that could be validated mechanically or independently?

Any resulting simplification belongs to a separately authorized harness-improvement arc after the `e3` experiment.