# PRE-MERGE DIRECTIVE — PRD-093 Windows Local Transport Foundation Reconciliation

**Status:** Proposed pre-merge directive  
**Applies to:** PRD-093 — Loyalty Printing Windows Certification branch  
**Related upstream:** FIB-H-POS-CLOUD-PRINT-CONNECTOR-001  
**Purpose:** Reconcile the Windows/Linux development bifurcation before PRD-093 is merged to `main`  
**Decision posture:** Mergeable only as local transport foundation, not as production cloud-print completion  

---

## 1. Directive

PRD-093 must not be merged into `main` as a completed production printing feature.

It may be merged only after it is explicitly reclassified as:

> **Windows local printer transport foundation.**

The branch preserves valuable Windows execution work, but it does not solve the production cloud-to-local delivery problem for PT-2 on Vercel.

Production print delivery is now owned by the cloud connector arc:

```text
FIB-H-POS-CLOUD-PRINT-CONNECTOR-001
→ outbound PT-2 print connector
→ platform-agnostic cloud delivery
→ Windows Winspool or Linux CUPS local execution
```

---

## 2. Why this directive exists

The current development pipeline has bifurcated:

```text
Linux path
  → CUPS local transport proof

Windows path / PRD-093 branch
  → Winspool RAW local transport proof

Production PT-2
  → Vercel-hosted cloud application
  → cannot call workstation localhost directly
```

PRD-093 proves useful Windows-local behavior, but production still requires a cloud-to-local delivery mechanism.

Without this directive, merging PRD-093 risks creating a false claim that production printing is complete or Gate E2-certified when only local Windows transport has been proven.

---

## 3. Reclassification requirement

Before merge, PRD-093 documentation and branch notes must be patched to state:

```yaml
PRD_093:
  status: local_transport_foundation
  production_dispatch: not_delivered
  cloud_connector_delivery: out_of_scope
  Gate_E2: not_satisfied
  merge_role: reusable_windows_backend_for_future_connector
```

The branch must not claim:

- production-ready printing;
- Vercel-compatible dispatch;
- production Gate E2 certification;
- complete cloud-to-local print delivery;
- browser, LAN, or server-to-localhost production resolution.

---

## 4. What PRD-093 may contribute to `main`

The following artifacts are valid to preserve and merge if tests pass:

```yaml
reusable_outputs:
  - windows_spooler_adapter
  - native_winspool_helper
  - simulated_windows_spooler
  - ESC_POS_rendering_parity
  - canonical_result_mapping
  - timeout_to_unknown_mapping
  - trusted_helper_path_guard
  - OS-neutral printer contract additions
```

These outputs become part of the local execution layer beneath the future connector.

They are not the connector itself.

---

## 5. Platform-agnostic target architecture

The cloud printing implementation must be platform-agnostic above the local adapter boundary.

```text
PT-2 cloud delivery layer
  → platform-agnostic

Connector orchestration layer
  → mostly platform-agnostic

Local service hosting
  → OS-specific

Printer execution adapter
  → OS-specific
```

| Layer | Posture | Notes |
|---|---|---|
| PT-2 cloud job creation | Platform-agnostic | Runs from Vercel |
| Job claim / polling / result reporting | Platform-agnostic | Same protocol for Windows and Linux |
| Receipt rendering | Platform-agnostic | Shared `ReceiptDocument` / ESC-POS rendering |
| Print outcome mapping | Platform-agnostic | Same `submitted`, `failed`, `unknown` vocabulary |
| Connector loop | Mostly platform-agnostic | Poll → claim → print → report |
| Service hosting | OS-specific | Windows Service vs systemd or equivalent |
| Print submission | OS-specific | Windows Winspool RAW vs Linux CUPS RAW |
| Installer / provisioning | OS-specific | Do not force a shared installer model |

---

## 6. Canonical local printer boundary

The future connector must call one local printer contract.

```text
Outbound PT-2 print connector
  → LoyaltyInstrumentPrinter<ReceiptDocument>
  → windows_spooler | cups
  → configured local printer
```

Above this boundary, cloud delivery must not know or care whether the host is Windows or Linux.

Below this boundary, OS-specific implementations are allowed and expected.

---

## 7. Forbidden merge outcomes

PRD-093 must not introduce or preserve:

- cloud logic inside the Windows adapter;
- Windows-only print-attempt semantics;
- Windows-only lifecycle vocabulary;
- new outcome states such as `printed`, `completed`, or `acknowledged`;
- `failure_domain=device`;
- browser fallback behavior;
- LAN/public agent exposure;
- production server-to-localhost assumptions;
- Windows as the architectural center of gravity for cloud delivery.

---

## 8. Required pre-merge patch checklist

Before PRD-093 enters `main`, perform the following:

```yaml
pre_merge_checklist:
  documentation:
    - relabel_PRD_093_as_local_transport_foundation
    - state_cloud_dispatch_not_delivered
    - state_Gate_E2_not_satisfied
    - cite_cloud_connector_FIB_as_successor_arc
  code_boundary:
    - verify_windows_adapter_sits_below_OS_neutral_contract
    - verify_no_cloud_delivery_logic_inside_windows_adapter
    - verify_no_browser_relay_or_LAN_assumption
    - verify_canonical_outcomes_only
  test_boundary:
    - preserve_windows_local_transport_tests
    - preserve_renderer_parity_tests
    - preserve_timeout_unknown_tests
    - do_not_present_local_helper_tests_as_production_E2
  merge_note:
    - branch_merged_as_reusable_backend_only
    - production_printing_remains_blocked_until_cloud_connector_arc
```

---

## 9. Branch disposition

Recommended disposition:

```yaml
PRD_093_branch:
  step_1: patch_docs_and_merge_notes
  step_2: confirm_tests_pass
  step_3: merge_to_main_as_local_transport_foundation
  step_4: start_cloud_connector_arc_from_main
```

If the branch cannot be patched without continuing to claim production readiness, do not merge it. Preserve it as a reference branch and extract only the local transport artifacts into a new integration branch.

---

## 10. Relationship to the cloud connector arc

The cloud connector arc owns:

- production Vercel-to-local delivery;
- connector job retrieval;
- safe job claim / lease;
- connector identity;
- result reporting;
- polling cadence;
- duplicate-safe redelivery;
- connector health;
- production Gate E2.

PRD-093 owns only:

- Windows local print execution;
- native RAW Winspool submission;
- local adapter parity;
- canonical outcome mapping at the local transport boundary.

The connector must be able to invoke either:

```text
windows_spooler
```

or:

```text
cups
```

without changing cloud delivery semantics.

---

## 11. Merge acceptance statement

PRD-093 may be accepted into `main` under this statement:

> PRD-093 is merged as a Windows local transport backend for the future PT-2 outbound print connector. It does not complete production cloud printing, does not satisfy Gate E2, and does not define the production dispatch topology. The production topology is governed by FIB-H-POS-CLOUD-PRINT-CONNECTOR-001.

---

## 12. Final rule

Do not let the existence of the Windows branch force the cloud connector to become Windows-shaped.

The correct dependency direction is:

```text
cloud connector defines an OS-neutral local execution contract
→ Windows and Linux adapters satisfy that contract
```

not:

```text
Windows adapter exists
→ cloud connector conforms to Windows assumptions
```

The branch may be merged only if this dependency direction is preserved.
