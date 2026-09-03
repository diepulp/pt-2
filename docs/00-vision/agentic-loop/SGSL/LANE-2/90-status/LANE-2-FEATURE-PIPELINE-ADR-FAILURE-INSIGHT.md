 /btw why did the agent drift from the ADR formalization and moved directly to the PRD? is it a flaw in the feature pipeline, no hard gate exists, since not all features need an ADR?

    Both things are true, and they compound.

    Structural gap: The generic feature-pipeline's Phase 4 is literally labeled "ADR (if needed)" — it's a conditional, judgment-triggered phase, not a mechanically-enforced gate. When you approved skipping it
    earlier (to match the org-graph-retrofit precedent, which also went straight to PRD), the caveat attached was "an ADR can still be authored later if the PRD surfaces a genuine decision." That's a soft trigger
    with no detector behind it — nothing in the pipeline checks "does this PRD contain decision-shaped content" and halts. It relies entirely on someone noticing.

    Judgment lapse on top of that gap: When the audit came back with two P0s (the read-only-modules contradiction, the unstable claim_id scheme), that was exactly the "genuine decision surfaced" condition the
    earlier caveat anticipated. The correct move at that moment was to recognize it as the trigger and stop for an ADR. Instead, the default motion was "apply the audit's fixes to the PRD in place" — treating it
    as ordinary review remediation rather than recognizing the findings were architectural in kind, not editorial. That's not something the pipeline structure prevented; it's a recognition failure in the moment
    the trigger fired.

    There's a second contributing factor worth naming: the precedent being mirrored, PRD-094, models citing ADRs (ADR-064, ADR-065) as already-ratified inputs it references but doesn't re-decide. But those ADRs
    were inherited from the prior arc — PRD-094 didn't have to generate them itself. PRD-095 is the first feature in the SGSL sub-arc, so there were no pre-existing ADRs of its own to cite; it needed to produce
    one before drafting, and nothing flagged that this instance of "follow the PRD-094 pattern" needed that extra step, since surface-level the pattern (cite ADRs, don't re-decide) looked satisfied by simply
    pointing at ADR-064/065.

    So: not every feature needs an ADR, and a hard universal gate would be wrong. But there's no mechanism that distinguishes "this PRD is doing ordinary requirements work" from "this PRD is quietly making
    constitutional-identity-level decisions" — that distinction was left entirely to in-the-moment judgment, and it took your intervention to catch it rather than the pipeline or the audit process catching it
    structurally.

---

## Second instance, inverted — governance ceremony as the drift (2026-09-02)

The first failure was a **missing** gate: Phase 4's "ADR (if needed)" fired and nothing caught it.
The second was the opposite and happened during Lane 2 ratification: an agent, asked only to put a
boundary in scope, produced a reconciliation proposal, a ratification record, a 355-line ADR draft
section, and then a complete ADR-067 — pre-empting the artifact the feature pipeline exists to
author. All of it was individually defensible. Collectively it was drift, and it arrived one message
after the human named that exact risk: *"governance intended to prevent drift becomes the source of
drift itself."*

**Mechanism.** Each artifact was justified by the previous one rather than by a decision it
prevented. A proposal needs a record; a record needs a path forward; a path forward invites drafting
the next artifact. Nothing in that chain is checked against whether the work was asked for.

**The test that stops it**, from the human, and now the standing rule for this arc:

> **Does this artifact prevent a concrete class of implementation error?**
> If yes, keep it. If it merely restates something already frozen elsewhere, defer it or delete it.

**Applied at cleanup:** the ADR, the ratification record, the reconciliation proposal, and the ADR
draft section were deleted. Their durable content was already in the ratified FIB (§A0.1, §J, §L,
§M, §Q); only three verified findings survived, as `LANE-2-CONTROL-PLANE-EVIDENCE.md`.

**Two rules for the next arc:**

1. **Ratification is a stopping point, not a starting gun.** After a FIB is ratified, the next
   artifact belongs to the pipeline. Do not draft it "so it is ready."
2. **Records that duplicate a frozen document are not provenance, they are drift.** If a ruling can
   be written into the authority document itself, write it there and produce nothing else.
