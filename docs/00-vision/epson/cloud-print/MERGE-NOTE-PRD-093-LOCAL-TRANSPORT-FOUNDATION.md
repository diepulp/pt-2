# MERGE NOTE — PRD-093 as Windows Local Transport Foundation

**Date:** 2026-07-04
**Branch:** `epson-win-dep` → `main`
**Governs:** [PRE-MERGE-DIRECTIVE-PRD-093-LOCAL-TRANSPORT-FOUNDATION](./PRE-MERGE-DIRECTIVE-PRD-093-LOCAL-TRANSPORT-FOUNDATION.md)
**Successor arc:** [FIB-H-POS-CLOUD-PRINT-CONNECTOR-001](./FIB-H-POS-CLOUD-PRINT-CONNECTOR-001.md)

---

## Merge acceptance statement

> PRD-093 is merged as a **Windows local transport backend** for the future PT-2 outbound
> print connector. It does **not** complete production cloud printing, does **not** satisfy
> Gate E2, and does **not** define the production dispatch topology. The production topology
> is governed by FIB-H-POS-CLOUD-PRINT-CONNECTOR-001.

`production_printing` remains **blocked** until the cloud connector arc lands.

---

## Directive claims — substantiation against as-built code (2026-07-04)

Each directive claim was verified against the current branch, not accepted on assertion.

| Directive claim | Verdict | Evidence in the branch |
|---|---|---|
| Dispatch is **server-side loopback**, not cloud-reachable | ✅ Substantiated | `services/loyalty/printing/http.ts::resolveServerPrintConfig` reads `LOYALTY_PRINT_AGENT_URL` and POSTs server-side; `agent/loopback-agent.ts::isLoopbackUrl` refuses any non-loopback host (`127.0.0.1`/`localhost`/`::1` only). A Vercel server cannot reach `127.0.0.1:9099` on the operator workstation. |
| Production dispatch **not delivered** | ✅ Substantiated | `EXEC-093-DOD-REPORT.md`: `production_certified: ⛔ PENDING`, `windows_artifact_validated: ⛔ PENDING`. No cloud-to-local delivery mechanism exists in this branch. |
| **Gate E2 not satisfied** | ✅ Substantiated (no contradiction) | PRD-093 doc §1 already states "production rollout remains **blocked** until Gate E2." DOD report confirms `production_certified: PENDING`. `powershell_parser_status: pending` (no Windows/pwsh runner) → `windows_artifact_validated` cannot be true. |
| Windows adapter sits **below** an OS-neutral contract | ✅ Verified | `adapters/windows-adapter.ts` imports the shared `contract.ts` port and reuses the CUPS mappers (`mapAgentResponseToOutcome`, `mapTransportErrorToOutcome`, `deriveJobKey`) — no forked mapper. GATE-PLATFORM-1: zero winspool/ESC-POS strings above the boundary. |
| **No cloud delivery logic** inside the Windows adapter | ✅ Verified | `windows-adapter.ts` only renders the canonical document and POSTs to the loopback agent; contains no polling, job-claim, lease, or connector-identity logic. |
| **No browser relay / LAN** assumption | ✅ Verified | Loopback-only bind (DEC-WIN-02 D1); `isLoopbackUrl` rejects LAN/public hosts; INV-5 forbids `window.print()` fallback (no such call in the printing service). |
| **Canonical outcomes only** — no `printed`/`completed`/`acknowledged`/`failure_domain=device` | ✅ Verified | `contract.ts` `PrintResultStatus = requested \| submitted \| failed \| unknown`; `PrintFailureDomain = render_validation \| transport_submission` (no `device`). The agent-local spooler word `completed` exists only in the **agent seam** and maps to canonical `submitted` (`cups-adapter.ts:77` AC1: "`completed` maps to `submitted`, never a stronger state") — it never enters the canonical contract (INV-4). |
| Reusable outputs preserved | ✅ Present | `windows-adapter.ts` (windows_spooler_adapter), `agent/windows-spooler-native.ts` + `native/` helper, `agent/windows-spooler-simulated.ts` (simulated spooler), parity suite (ESC-POS/canonical-result parity), shared mappers (canonical result / timeout→`unknown`), trusted-helper path guard (DEC-WIN-01), OS-neutral `contract.ts` additions. |

### Test boundary
- PRD-093 local transport + renderer-parity + timeout→`unknown` suites are preserved (see `EXEC-093-DOD-REPORT.md` inventory: contract-parity 14, localhost-security 11, distinguishability 7, spooler-escpos 13, script command-construction/integrity 47, audit-parity int 3).
- These are **local helper / adapter tests** and are **not** presented as production Gate E2 evidence.
- Pre-existing repo-wide failures (8 suites / 54 tests in `player-360`, `shift-dashboard-v3`, rating-slip, loyalty drawer, dashboard hooks, an eslint-rule test) are **outside PRD-093 scope** and pre-date this branch (documented in the DOD report). They are not introduced by this slice.

---

## Contradictions / tensions surfaced

1. **Title vs. merge role (labeling, not a factual conflict).** The canonical PRD is titled
   "Windows **Production Certification (Gate E2)**" and carries `status: Accepted`. That reflects
   the PRD's authored *goal* and EXEC-readiness — **not** an achieved certification. Left unpatched,
   a reader could mistake "Accepted" for "production-certified." Resolved by the reclassification
   banner added to the PRD doc head on 2026-07-04.

2. **GAP-3 signing is code-complete but not cert-proven.** The manifest-signing model (Option C2,
   detached CMS on `manifest.json.p7s`) is implemented and unit-green, but a real signed package
   requires a real code-signing cert on the certification host (`SUPPLY-CHAIN-ACCEPTANCE.md`:
   PENDING-ON-CERT-HOST). The green live run used `-ValidationMode` (signature stubbed, hashes +
   closed-world still enforced). This is consistent with "foundation, not certified" and does **not**
   block the foundation merge; it **does** remain a Gate E2 prerequisite.

3. **Topology decision belongs to the successor arc, not this merge.** The as-built server→loopback
   dispatch only works because dev server and agent are co-located. The production topology
   (co-located self-hosted server vs. the outbound connector) is explicitly **out of scope** here and
   owned by FIB-H-POS-CLOUD-PRINT-CONNECTOR-001. Merging as a foundation does not commit `main` to any
   production topology.

---

## Pre-merge checklist status (directive §8)

```yaml
documentation:
  relabel_PRD_093_as_local_transport_foundation: done   # banner on docs/10-prd/PRD-093-*.md
  state_cloud_dispatch_not_delivered: done              # this note + banner
  state_Gate_E2_not_satisfied: done                     # this note + banner
  cite_cloud_connector_FIB_as_successor_arc: done       # links to FIB-H-POS-CLOUD-PRINT-CONNECTOR-001
code_boundary:
  verify_windows_adapter_sits_below_OS_neutral_contract: verified
  verify_no_cloud_delivery_logic_inside_windows_adapter: verified
  verify_no_browser_relay_or_LAN_assumption: verified
  verify_canonical_outcomes_only: verified
test_boundary:
  preserve_windows_local_transport_tests: preserved
  preserve_renderer_parity_tests: preserved
  preserve_timeout_unknown_tests: preserved
  do_not_present_local_helper_tests_as_production_E2: honored   # stated explicitly above
merge_note:
  branch_merged_as_reusable_backend_only: recorded
  production_printing_remains_blocked_until_cloud_connector_arc: recorded
```

## Disposition

Steps per directive §9: (1) docs + merge note patched ✅ → (2) confirm PRD-093-scoped tests pass →
(3) merge to `main` as local transport foundation → (4) start the cloud connector arc from `main`.
The dependency direction is preserved: the OS-neutral local execution contract is defined first; the
Windows adapter satisfies it. The connector is **not** made Windows-shaped.
