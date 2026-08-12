# Ratification-State Verification Record — PRD-094 / EXEC-094 WS0

> **Verdict: both items RESOLVED by actual human ratification acts on 2026-08-12.**
> Neither was cured by editing prose, and neither had a deferral lane available.
> Closes DA-EXEC-094 **VER-1** (FIB) and **VER-2** (RCA). Produced by EXEC-094 WS0 per DEC-094-9.

| Item | State as found (2026-08-11) | State now (2026-08-12) |
|---|---|---|
| FIB scope authority | Proposed — awaiting human ratification; zero git history | **Ratified** 2026-08-12 |
| RCA investigation findings | "Forensic investigation"; zero `ratif` occurrences | **Ratified** 2026-08-12, observation-scoped |

---

## 1. FIB — `FIB-org-graph-governance-retrofit.md`

### 1.1 State as found

- Status block read **"Proposed — awaiting human ratification"**, unchanged since the 2026-07-29 PATCH-DELTA revision.
- `git log` on the file returned **zero commits** — never committed to version control.
- **Contradiction (DA VER-1):** `ADR-064` and `ADR-065`, both dated 2026-08-06 and both `status: Accepted`, each asserted in frontmatter that this FIB *"was ratified 2026-08-06."* No ratification record, revision note, or commit substantiated that claim anywhere on disk. Both ADRs were themselves uncommitted.

Recorded as found, resolved in neither direction by the build.

### 1.2 Why no "correct the language instead" branch existed

This EXEC's own frontmatter names the FIB as `fib_h` — **the scope authority**. An unratified scope authority is not a wording defect. Correcting ADR-064 / ADR-065 / PRD language to stop calling it ratified would only make every downstream document agree that this build has no ratified scope authority at all — which is the absence of a licence to build, not a cure for one.

The only two cures were: an actual human ratification act, or explicitly substituting some other already-ratified artifact as scope authority. The latter would itself be a scope decision no agent may self-authorize, and this EXEC does not do it.

### 1.3 Resolution

**Ratified 2026-08-12 by Vladimir Ivanov** (human, sole maintainer). Ratification Record added to the FIB Status block; the 2026-07-29 revision note's "status unchanged / awaiting ratification" line marked superseded.

- **Body ratified:** the document as of the 2026-07-29 PATCH-DELTA revision — ten amendments, two consistency edits, three second-pass clarifications. Unedited by the act.
- **Ratifies:** the *scope boundary* — §7 exemplar, §9 five-state proof, §8 exclusions, §13 expansion gate.
- **Does NOT ratify:** any authority-site assignment; any conclusion about who owns the accrual basis; any §13 item. **The §6 schema re-freeze remains a separate human act, gated at WS3** — this ratification does not perform it or pre-authorize it.

### 1.4 Date reconciliation

The recorded ratification date is **2026-08-12 — the date of the act — not 2026-08-06.** ADR-064 and ADR-065 frontmatter has been corrected accordingly, each carrying a `scope_authority_note` recording plainly that **both ADRs predate their own scope authority's ratification**. Their own decision dates are unchanged.

Backdating the ratification to 2026-08-06 to make the ADRs retroactively correct was available and was **rejected**: it would have destroyed the one property that makes a ratification record worth keeping. The ordering anomaly is preserved on the record instead.

## 2. RCA — `LOYALTY-DECAY-GENEALOGY-RCA.md`

### 2.1 State as found

- Header read **"Status: Forensic investigation"** / **"Method: 4 parallel evidence agents"**.
- `grep -ci ratif` over the file returned **0**.
- **Mismatch (DA VER-2):** PRD-094 AC-1 and AC-2 both describe it as a *"human-ratified investigation finding."* That description was not yet true.

### 2.2 Why no "correct the language instead" branch existed

EXEC-094 WS1 hardcodes `governance_binding.authority_site.observation_status: ratified` onto the **real `e3` edge**, sourced from this document. There is no way to author that literal value truthfully unless the RCA has actually been ratified. Deferring would not have accepted a residual risk — it would have made WS1 write a false value into the constitutional graph.

### 2.3 Resolution

**Ratified 2026-08-12 by Vladimir Ivanov** (human, sole maintainer), reviewed **as-is** on the base arc's precedent, without re-running the investigation.

**Corroboration supporting review-as-is:** the findings are independently corroborated by `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (fracture register L-01…L-15) and by the specific migration line-ranges cited as evidence, each confirmed present on disk.

**Ratified as OBSERVATIONS (ADR-065 `observation_status`):**

1. §5 root cause — *point-of-need authority accretion under a missing-control substrate*
2. §7 missing-control class, including the per-invariant control gaps WS1 binds to `inv-one-theo-authority`, `inv-durable-close-to-accrual-obligation`, `inv-ledger-balance-conservation`
3. The implemented-but-bypassed accrual posture, at two **distinct** code evidence paths:
   - `implemented` — `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:114-124`
   - `bypassed` — `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276`

**Expressly NOT ratified:** any `authoritative_site` assignment; any conversion of an observation into an authority decision (`observation_status` and `authority_status` remain independent per ADR-065); any remediation or design proposal; anything beyond LoyaltyService.

### 2.4 Why the scope bound is load-bearing

WS1's hardcoded `observation_status: ratified` is truthful **only** under the observation-scoped reading. A flat ratification — "these findings are ratified" — could be read as licence to assign an `authoritative_site`, which is precisely the constitutional act this exemplar exists to demonstrate *routing to a human* rather than performing. The bound is what keeps the represent-vs-decide firewall (FIB §5 / ADR-065) intact through WS1.

The AC-1 provenance requirement is satisfied in the exact shape the PRD demands: the ratified investigation finding establishes the **observation** that the accrual path is implemented-but-bypassed; it does **not** establish who owns the meaning or what the architecture should be.

## 3. WS0 acceptance criteria — disposition

- [x] FIB ratification state recorded as found — header language, last revision date, absent git history, and the unresolved ADR-064/065 contradiction
- [x] RCA ratification state recorded as found — header language, zero `ratif` occurrences, mismatch with PRD AC-1/AC-2
- [x] Neither silently resolved in either direction
- [x] FIB: a real, dated, locatable human ratification record now exists
- [x] RCA: a real, dated, locatable human ratification record now exists
- [x] No prose-correction substitute used for either
- [x] Both artifacts committed to version control (`dfb37abb`), closing the "no git history" finding

**FIB item: RESOLVED. RCA item: RESOLVED.** Both by actual ratification acts.

---

*Scope: this record disposes of the FIB and RCA items only. C8 is recorded separately in [`C8-org-graph-change-control-verification.md`](./C8-org-graph-change-control-verification.md). SEC-NOTE Disposition Amendment 1 governs C8 alone and does not reach either item above — those had no deferral lane, and none was used.*
