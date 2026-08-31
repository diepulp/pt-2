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
