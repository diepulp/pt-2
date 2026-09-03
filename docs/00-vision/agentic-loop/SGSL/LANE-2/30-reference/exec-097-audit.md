# EXEC-097 Audit

## P0 — `GATE_R6` Is Simultaneously “Already PASS” and Still Dependent on Unverified WS11 Evidence

The head-gate disposition now says:

```text
GATE_R6 — PASS: SELECTION SURVIVES
```

But the actual `GATE_R6` workstream still correctly says it:

- Depends on WS11.
- Uses WS11's verified pin as the evidentiary baseline.
- Must produce the comparative re-examination artifact before implementation.

Meanwhile WS11 has not run yet; the LangGraph pins are explicitly still only candidates.

So the lifecycle currently reads:

```text
human says GATE_R6 PASS
        ↓
WS11 later determines whether chosen runtime
even imports / supports required APIs
        ↓
GATE_R6 runs comparative re-examination
```

The human ruling we made earlier was sufficient to settle the architectural disposition—LangGraph survives the conceptual R3/R4/R5 comparison—but it was explicitly conditional on WS11 verifying the concrete pin.

Therefore distinguish the two:

```text
R6 human architectural ruling
    = SELECTION SURVIVES, provisionally

WS11
    = verify actual runtime pin/API warrant

formal GATE_R6 closure
    = reaffirm ruling against verified pin
      OR reopen if WS11 refutes a required capability
```

I would change the head disposition from `PASS` to something like:

> `GATE_R6` — HUMAN DISPOSITION RECORDED: SELECTION SURVIVES SUBJECT TO WS11 PIN VERIFICATION. Formal gate closure occurs in Phase 2 after WS11.

If WS11 confirms R3/R4/R5, Phase 2 becomes a short evidentiary ratification, not another architecture debate.

That preserves both our earlier decision and ADR-067-B §2.4's requirement that runtime claims become warrant only after pin verification.

## P1 — The Venv Is Now Load-Bearing but WS11 Never Explicitly Owns Its Creation

The repaired script-test correctly uses:

```sh
./.venv/bin/python
```

And fails with:

```text
run WS11 first
```

Good.

WS11 also says:

> Confirm pinned runtime and checkpointer support Python 3.14.6 and import successfully.

But nowhere does WS11 explicitly require:

- Create `tools/organism-graph/.venv`.
- Install the exact verified pins into it.
- Record interpreter/runtime versions.

Yet every implementation gate after Phase 1 depends on exactly that environment.

Make this a WS11 output/obligation:

```sh
python3.14 -m venv .venv
```

- Install baseline dependencies plus exact runtime pins.
- Verify imports/APIs.
- Record:
  - Python version.
  - LangGraph version.
  - Checkpoint version.

The `.venv` itself need not be a tracked output, but its lifecycle needs to be explicit because it has become part of the canonical execution environment.

## P1 — `requirements-delta` Is Mechanically Enforced, but Its Allowlist Risks Being Self-Authorized

This is a much better gate now:

```text
requirements_after - requirements_before
    ==
approved_delta
```

And the negative tests are excellent.

But both of these are produced by WS11:

- The modified `requirements.txt`.
- `PRD-096-approved-requirements-delta.txt`.

If the verifier only checks one against the other, WS11 could accidentally add:

```text
foo==1.2.3
```

And also place `foo==1.2.3` in its own “approved” delta. Mechanically green, but not actually approved.

The authority anchor should be the verified runtime pin record, whose package set is constrained by AC-18.

Require the verifier to prove:

```text
approved_delta
    ==
dependency pins explicitly authorized
by LANE-2-RUNTIME-PIN-RECORD.md
```

Then:

```text
requirements_after - requirements_before
    ==
approved_delta
```

Even better, generate the machine-readable delta from the pin record rather than maintain two independently authored lists.

This prevents the controlled-delta gate from becoming self-referential.

## Previous Findings: Closed

I confirm the earlier issues are now properly handled:

- `requirements.txt` removed from immutable containment hashing.
- Controlled delta now has a real failing verifier.
- Bash-specific `shopt` removed.
- Empty-glob and fail-fast behavior explicitly tested.
- System Python vs Lane-2 venv is deliberately separated.
- `DEC-097-1` now proves visible + unwritable, not “hidden fields = safe”.
- Collision register uses the same rationale.
- Interrupt replay/idempotency is now a concrete WS11 verification and WS6 ordering rule.
- `granted_by` provenance is correctly frozen to explicit human input.

There is one small P3: `WS0_BASELINE.gate` still says `script-test`, although Phase 0 correctly invokes `containment-baseline`. I would change the workstream's own `gate` to `containment-baseline` so the two representations agree.
