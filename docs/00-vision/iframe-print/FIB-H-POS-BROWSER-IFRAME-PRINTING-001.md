# Feature Intake Brief

## A. Feature Identity

- Feature name: Browser Iframe Receipt Printing
- Feature ID / shorthand: FIB-H-POS-BROWSER-IFRAME-PRINTING-001
- Related wedge / phase / slice: POS loyalty receipt printing pilot
- Requester / owner: Product / Architecture Review
- Date opened: 2026-07-07
- Priority: P0
- Target decision horizon: Pilot

## B. Operator Problem Statement

Floor operators need a simple way to print loyalty receipts from the web app on a workstation-connected Epson printer without introducing a separate cloud-to-local delivery service. The operator should be able to click print, see the browser print dialog, select the Epson printer or use the default Epson printer, and let the operating system/browser print pipeline submit the job.

## C. Pilot-Fit / Current-Slice Justification

This belongs in the current pilot because the business need is workstation receipt printing, not autonomous printer orchestration. If browser-mediated printing produces acceptable Epson receipts with a tolerable operator click path, the pilot can validate the loyalty issuance workflow without adding new connector identity, lease, report, replay, or device-delivery infrastructure.

## D. Primary Actor and Operator Moment

- Primary actor: Pit boss, floor supervisor, or authorized loyalty operator
- When does this happen? During loyalty instrument issuance or reprint from the active workstation
- Primary surface: Existing loyalty issuance / print result surface
- Trigger event: Operator chooses to print a loyalty receipt for an issued instrument

## E. Feature Containment Loop

1. Operator completes or reaches a loyalty receipt print action -> system renders the canonical receipt as an HTML print document.
2. Operator clicks Print -> system loads the receipt document into a hidden or visible iframe.
3. System calls `iframe.contentWindow.print()` -> browser opens the native print dialog.
4. Operator selects the connected Epson printer, or accepts the Epson default printer -> browser/OS submits the print job to the installed printer driver.
5. System records that browser print was invoked -> operator sees a requested / print-dialog-opened state, not a guaranteed physical-print success claim.
6. Operator may manually retry/reprint from the same surface if the dialog is cancelled, the wrong printer is chosen, or the receipt does not emerge.

## F. Required Outcomes

- A loyalty receipt can be rendered as a browser-printable HTML document sized for Epson receipt output.
- The print action opens the browser print dialog via an iframe-backed print flow.
- The operator can select an installed Epson printer or rely on the Epson default printer.
- The system does not claim physical print success from `afterprint`, dialog open, or browser invocation alone.
- Reprint remains manually available from the existing operator surface.
- The implementation reuses existing receipt content, receipt formatting, and Epson-oriented print assumptions where applicable.

## G. Explicit Exclusions

- No cloud-to-local connector service.
- No connector identity, connector credential, connector registration, rotation, or revocation.
- No claim / lease / report protocol.
- No server-side proof that the printer physically printed.
- No silent printer targeting unless already provided by browser / OS / kiosk configuration outside this feature.
- No raw ESC/POS browser device control.
- No WebUSB, WebSerial, native app bridge, localhost relay, or browser extension.
- No new printer fleet dashboard, connector health model, analytics, or device inventory.
- No new RLS lane or database execution-role model for printer delivery.
- No automatic reprint.

## H. Adjacent Ideas Considered and Rejected

| Idea | Why it came up | Why it is out now |
|---|---|---|
| Silent cloud-to-local connector | Would give stronger delivery control and server-observed result reporting | Too large for the immediate pilot goal; this feature intentionally tests browser-mediated printing first |
| WebUSB / WebSerial direct Epson control | Could target a device more directly from the browser | Browser support, permissions, Epson command handling, and operational friction exceed this pilot slice |
| Localhost print bridge | Prior local adapter work can print through the workstation | Reintroduces local service installation and trust-boundary complexity that this FIB is avoiding |
| Print success finalization | Operators want to know whether paper printed | Browser printing cannot reliably prove physical output; this slice records print invocation only |
| Printer selection management | Useful when many workstation printers exist | Current slice relies on browser/OS printer selection or default printer configuration |

## I. Dependencies and Assumptions

- The workstation has the Epson printer installed and reachable through the operating system printer subsystem.
- The browser allows user-initiated `window.print()` / iframe print invocation.
- The operator is present to handle the browser print dialog.
- Existing receipt content and formatting can be rendered as printable HTML.
- The receipt format can be adjusted with print CSS for Epson receipt width, such as 58mm or 80mm, without changing loyalty issuance semantics.
- Browser events such as `afterprint` are treated only as UI flow signals, not proof of physical printing.

## J. Out-of-Scope but Likely Next

- Kiosk/default-printer workstation configuration guide if the pilot requires fewer clicks.
- Receipt CSS refinement after testing on the target Epson printer.
- Optional operator-facing troubleshooting copy for cancelled print dialog, wrong printer, or printer offline.

## K. Expansion Trigger Rule

Amend this brief if any downstream artifact proposes:

- direct device communication beyond browser/OS printing;
- a non-human print path;
- silent printer selection controlled by the web app;
- printer health, connector health, or delivery reporting;
- new printer-related database tables;
- any claim that the system can prove physical printing occurred;
- any new actor besides the operator using the browser print dialog.

Any such change is a scope expansion, not an implementation detail.

## L. Scope Authority Block

- Intake version: v1
- Frozen for downstream design: Yes
- Downstream expansion allowed without amendment: No
- Open questions allowed to remain unresolved at scaffold stage:
  - Target receipt width: 58mm, 80mm, or both
  - Whether the iframe should be hidden or visible during pilot testing
  - Whether the operator surface should label the result `print_requested`, `print_dialog_opened`, or equivalent
- Human approval / sign-off: Pending

## M. Scope Summary

This feature delivers browser-mediated receipt printing only. The app renders an HTML receipt, loads it into an iframe, invokes the browser print dialog, and lets the operator/OS send the job to the Epson printer. The feature intentionally accepts that the browser cannot prove physical print success.
