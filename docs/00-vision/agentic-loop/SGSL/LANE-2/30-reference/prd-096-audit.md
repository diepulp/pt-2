I would hold prd-approved for one final P1 patch. The previous audit findings are genuinely closed, but v0.5 exposes a deeper consequence of the now-stricter taxonomy.

P1 — human_gate_decisions[] cannot itself be human-only

Appendix C currently says:

human_gate_decisions[] — human-only

But §C.4 now correctly establishes that an entry contains two different authority classes:

human_gate_decision
├ decision human-only
├ granted_by human-only
├ rationale human-only
├ selected_route human-only
├ granted_at capability-produced
└ bound_checkpoint_id capability-produced

Those two statements cannot simultaneously satisfy ADR-067-A's rule:

every case-state field belongs to exactly one write-authority class.

The aggregate object is being treated as one field while its members have mixed authorities.

This matters because Gate L2-H1 is ratifying this exact boundary. It cannot ratify “human-only” for the aggregate and then permit a capability to write part of that aggregate.

Narrow fix

Do not invent a fifth class. Make the authority assignment apply to the leaf fields of the structured gate record.

For example:

human_gate_decisions[] structured append-only record

decision human-only
granted_by human-only
rationale human-only
selected_route human-only

granted_at capability-produced
bound_checkpoint_id capability-produced

Then explicitly define the gate-recording capability as the atomic assembler, not semantic author:

human supplies HG-1…HG-4 +
runtime supplies timestamp/checkpoint id
↓
gate-recording capability
↓
append one immutable HumanGateDecision record

The capability is allowed to assemble/persist the human values; it does not become their author.

This is actually a cleaner application of the insight you just articulated: authority follows information provenance, not who happens to execute the write operation.

I would update the “17 fields, exactly one class” claim accordingly. Either count leaf authority-bearing fields, or state that structured records are decomposed to leaf fields for classification.

P1/P2 — make the gate's semantic-basis binding explicit

§C.3 says:

HumanGateGranted is constructible only from a decision whose bound semantic basis is still current.

But the gate record itself stores:

case_id
bound_checkpoint_id

not an explicit semantic-basis reference.

This can still work if the intended invariant is:

bound_checkpoint_id
↓ identifies
historical CaseState
↓ contains
sgsl_projection / sgsl_basis

If that is the design, say it explicitly. Otherwise EXEC has to invent what “decision bound to basis A” actually means.

No new digest or Lane 1 identity is needed. A sentence is sufficient:

The decision's semantic basis is the immutable SGSL projection contained in the checkpoint identified by bound_checkpoint_id; no separate Lane-2-minted semantic identity is introduced.

That keeps it congruent with ADR-067-D.

Everything from the previous audit is now closed

I confirm the important repairs are coherent:

RouteAuthorization is consistently one constructor.
sgsl_basis is correctly derived convenience metadata, not a projected identity.
opened_at, granted_at, and bound_checkpoint_id correctly cross to capability-produced because they introduce external information.
AC-3 now has a genuine two-object fidelity check.
The single SGSL call-site invariant is consistent through E2/E7/E9.
stale decisions lose authorizing force while preserving history.
the language/runtime boundary remains deferred to EXEC.

One trivial P3: Appendix E orders v0.5 before v0.4. Reverse those rows when touching the file.

Verdict

No P0, no architectural drift, no reason to stop the pipeline.

One final blocking correction:

classify the members of human_gate_decisions[], not the mixed-authority aggregate as human-only.

Then make the checkpoint→semantic-basis relationship explicit and fix the version-history ordering. After that I would give prd-approved.
