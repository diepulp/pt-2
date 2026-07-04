# FIB-H — Production Cloud-to-Local Loyalty Printing Integration

**Status:** Proposed — pipeline intake  
**Artifact type:** Feature Intake Brief — Human Scope Authority  
**Feature ID:** FIB-H-POS-CLOUD-PRINT-CONNECTOR-001  
**Feature name:** Production Cloud-to-Local Loyalty Printing Integration  
**Related predecessor:** PRD-093 Windows local transport foundation  
**Priority:** P0  
**Primary owner:** Product / Architecture  
**Date opened:** 2026-06-25  

> **One-line intent:** Enable the Vercel-hosted PT-2 application to deliver authorized loyalty-instrument print work to a locally configured Windows or Linux printer through an outbound PT-2 print connector, without exposing the workstation or replacing the existing local spooler implementations.

---

## Pilot cardinality boundary

The initial slice is limited to:

- one pilot property;
- one registered connector;
- one locally configured printer target;
- loyalty instruments only;
- one job claimed and processed at a time;
- manual Print and Reprint only;
- bounded polling and retry;
- existing `jobKey` as the duplicate barrier.

The slice must not introduce generalized connector discovery, fleet management,
multi-printer routing, batch processing, unattended printing, or cross-property
job distribution.

 **Expansion triggers**: 
  requires_fib_amendment:
    - second_connector_per_property
    - second_printer_target
    - cross_property_routing
    - connector_fleet_dashboard
    - generalized_offline_queue
    - batch_or_unattended_printing

## A. Feature identity

**Feature name:** Production Cloud-to-Local Loyalty Printing Integration  
**Feature ID:** FIB-H-POS-CLOUD-PRINT-CONNECTOR-001  
**Related slice:** Production print delivery topology — cloud-to-local connector introduction  
**Owner:** Product / Architecture  
**Priority:** P0  
**Target horizon:** Before further production certification or deployment of the loyalty-printing path

---

## B. Operator problem statement

An authorized operator must be able to request a loyalty-instrument print from production PT-2 on Vercel, and the assigned property workstation must execute that print through its locally configured printer path.

The current local implementation proves Windows and Linux printer transport, but Vercel cannot directly reach a workstation-local agent over `127.0.0.1`. Without a cloud-to-local delivery mechanism, production PT-2 cannot invoke the proven local printer path.

---

## C. Current-posture justification

PRD-093 Phase 1 established:

- an OS-neutral printer contract;
- Windows RAW Winspool execution;
- Linux CUPS execution;
- canonical ESC/POS rendering;
- canonical outcome mapping;
- idempotency and reprint lineage;
- locally configured printer targets.

Those foundations do not solve delivery from Vercel to the property workstation. This feature is required before Gate E2 can certify an end-to-end path that production actually uses.

---

## D. Selected high-level mechanism

> **A PT-2-managed outbound print connector runs beside the locally configured printer and retrieves authorized print work from PT-2 through connector-initiated outbound HTTPS polling.**

```text
PT-2 on Vercel
    ↓ authorized print work
Outbound PT-2 print connector
    ↓ existing local printer contract
Windows Winspool RAW | Linux CUPS RAW
    ↓
Configured property printer
```

The connector calls PT-2. PT-2 does not initiate an inbound connection to the workstation.

---

## E. Primary actors

- **Operator:** Pit boss or administrator authorized to print or reprint a loyalty instrument.
- **Local system actor:** PT-2 print connector running on the property workstation or approved local host.
- **Cloud authority:** PT-2 production application hosted on Vercel.
- **Operational administrator:** Person responsible for connector and local printer provisioning.

---

## F. Feature Containment Loop

1. Operator selects Print or Reprint in production PT-2.
2. PT-2 validates the operator, instrument, and print eligibility.
3. PT-2 creates or resolves the canonical `print_attempt` and makes one authorized print job available to the assigned connector.
4. The local connector polls PT-2 over outbound HTTPS.
5. The connector identifies one authorized job assigned to its property or workstation scope.
6. The connector safely claims the job before local execution.
7. The connector invokes the existing OS-neutral local printer contract.
8. Windows executes through RAW Winspool; Linux executes through CUPS.
9. The connector reports the bounded local result to PT-2.
10. PT-2 finalizes the canonical outcome as `submitted`, `failed`, or `unknown`.
11. Idempotent redelivery or connector retry does not produce a duplicate physical print.
12. Explicit reprint remains a new governed print instance with existing lineage semantics.

---

## G. Required outcomes

- Production Vercel can deliver print work to a private property workstation without inbound workstation exposure.
- The connector initiates all cloud communication over outbound HTTPS.
- The browser is not responsible for localhost transport or authoritative result reporting.
- Existing Windows and Linux printer implementations remain reusable.
- Printer drivers and queue configuration remain local to the operating system.
- The connector safely claims one authorized job before invoking the printer.
- Redelivery remains duplicate-safe through the existing durable print identity.
- The connector returns only the existing canonical outcomes.
- Gate E2 can later certify the actual production path from `pt2.app` to the real printer and back to the authoritative audit record.

---

## H. Explicit exclusions

- No browser-to-localhost print relay.
- No browser-held printer or connector credential.
- No inbound LAN or public listener for cloud delivery.
- No local full PT-2 deployment solely to enable printing.
- No third-party cloud-print vendor.
- No generic cloud-print platform.
- No replacement of Windows Winspool or Linux CUPS.
- No cloud-side printer driver or queue ownership.
- No new operator-visible lifecycle state.
- No `printed`, `completed`, `acknowledged`, `PrinterFault`, or `failure_domain=device`.
- No batch, scheduled, or unattended loyalty printing.
- No automatic reprint after uncertain delivery.
- No expansion to unrelated documents.
- No persistent WebSocket transport in the initial slice.
- No fleet-management system beyond minimum pilot connector assignment.

---

## I. Preserved predecessor contracts

```text
LoyaltyInstrumentPrinter<ReceiptDocument>
ReceiptDocument
ESC/POS renderer
document hash
print_attempt ownership
requested → submitted | failed | unknown
submitted ≠ physically printed
explicit reprint lineage
durable jobKey idempotency
Windows RAW Winspool implementation
Linux CUPS implementation
local printer_target_id resolution
no browser fallback
```

The connector sits above the local printer contract and must not fork the existing outcome mappers or spooler adapters.

---

## J. Adjacent ideas considered and rejected

| Idea | Why rejected for this slice |
|---|---|
| Browser relays to localhost | Makes the browser part of transport and complicates authoritative result handling |
| Vercel calls the local agent directly | Impossible across loopback/private-host boundaries |
| Expose the agent on LAN/public network | Violates the no-inbound boundary |
| Run PT-2 locally beside the printer | Creates a second application deployment model |
| Persistent WebSocket | Adds reconnect/session complexity not justified by current volume |
| Third-party cloud-print provider | Job limits, external dependency, unsuitable economics |
| Move printer configuration into cloud | Discards proven local OS printer configuration |

---

## K. Dependencies and assumptions

- PT-2 production remains hosted on Vercel.
- The local host can make outbound HTTPS requests.
- Windows and Linux local printer paths remain available.
- The printer is configured locally through the host OS.
- The connector can run as a supervised local process or service.
- Existing `jobKey` remains the durable duplicate barrier.
- PT-2 remains authoritative for operator authorization and `print_attempt`.
- A small polling delay is operationally acceptable.
- Production Gate E2 has not yet certified the cloud-to-local path.

---

## L. Decisions intentionally deferred to the feature pipeline

This FIB selects the mechanism but does not decide:

- cloud job persistence;
- claim or lease mechanics;
- polling cadence and backoff;
- connector identity and authentication;
- connector registration and revocation;
- result-reporting request shape;
- offline and reconnect behavior;
- connector packaging;
- Windows/Linux service hosting details;
- connector health presentation;
- cloud payload retention;
- whether the existing localhost HTTP agent remains internally useful.

These decisions must instantiate the outbound connector mechanism without reopening it.

---

## M. Expansion trigger rule

Amend this FIB before proposing:

- browser-mediated localhost transport;
- inbound LAN or public connector access;
- a second local PT-2 deployment;
- persistent WebSocket as primary transport;
- a third-party print provider;
- a generic cloud-print platform;
- a new printer family;
- new document families;
- a new print outcome or failure domain;
- automatic print or reprint;
- replacement of existing Winspool or CUPS implementations;
- cloud-side printer driver ownership;
- multi-property fleet administration beyond the pilot need.

---

## N. Scope authority block

**Intake version:** v0  
**Frozen for downstream design:** No — proposed for approval  
**Downstream expansion allowed without amendment:** No  
**Mechanism frozen on approval:** Outbound PT-2 print connector using connector-initiated HTTPS polling  
**Human approval:** Pending

---

## O. Production topology boundary

```yaml
production_print_topology:
  cloud_authority: PT-2 on Vercel
  delivery_runtime: PT-2 local print connector
  connection_direction: connector_to_cloud
  transport: outbound_https_polling
  browser_role:
    - initiate_print
    - display_status
  browser_not_responsible_for:
    - localhost_transport
    - printer_credentials
    - authoritative_result_reporting
  local_execution:
    windows: existing_winspool_raw
    linux: existing_cups
  inbound_workstation_exposure: none
  canonical_audit_owner: PT-2 cloud application
```

---

## P. Completion boundary

This feature is complete only when production can exercise:

```text
pt2.app
→ authorized print job
→ outbound connector retrieval
→ safe job claim
→ existing local printer contract
→ Winspool or CUPS
→ real configured printer
→ connector result report
→ canonical print_attempt transition
```

A local helper test is not completion.  
A connector simulation without cloud delivery is not completion.  
A cloud job without safe claim and deduplication is not completion.  
A physical print without authoritative result return is not completion.

---

## Q. Direction statement

The chosen direction is **outbound cloud-to-local delivery**, not remote access to the workstation.

The connector is a narrow delivery and execution component. It must:

- retrieve authorized work from PT-2;
- invoke the existing local printer contract;
- preserve duplicate safety;
- report the bounded outcome;
- remain private from inbound network access.

> **Keep printer configuration and physical execution local; keep authorization and audit authority in PT-2; connect them through a narrow outbound polling connector.**
