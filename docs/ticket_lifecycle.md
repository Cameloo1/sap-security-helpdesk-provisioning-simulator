# SAP Security Ticket Lifecycle

This lifecycle describes how SAP S/4HANA security tickets move through the help desk process in the MedCare Supplies Inc. simulator. It covers intake, analysis, approvals, and fulfillment for day-to-day SAP access management.

The model applies to user provisioning, role changes, segregation-of-duties (SoD)–sensitive requests, and emergency firefighter access, and enforces a consistent process across all business areas.

---

## Lifecycle Overview

- **New** – Ticket is logged and awaiting SAP Security triage.
- **In Progress** – SAP Security Analyst is actively analyzing and working the request.
- **Pending Approval** – Waiting for business or security authorization before changes can proceed.
- **Pending Info** – Waiting for additional information or documentation from the requester or business.
- **Resolved** – SAP changes are complete and the ticket is awaiting requester confirmation.
- **Closed** – Request is confirmed complete or auto-closed after the defined confirmation window.

---

## Detailed State Definitions

### New

- **Purpose**: Capture newly submitted tickets before any security review.
- **Typical Owner**: SAP Security / Service Desk queue.
- **Entry Criteria**:
  - Ticket created by Service Desk, HR onboarding, business requester, or automated feed.
  - `request_type`, `priority`, and requester details recorded.
- **Exit Criteria**:
  - Initial triage completed.
  - Request type and priority validated or corrected.
  - SoD pre-check triggered if the request is role-related.
  - Ticket assigned to a named analyst and moved to **In Progress**.
- **Relevant Fields**:
  - `priority` set based on business impact and request type.
  - `sod_flagged` defaults to `No`.
  - `approval_status` remains `Not Requested`.
  - `sla_breached` stays `No` unless triage already exceeds defined thresholds.

---

### In Progress

- **Purpose**: Perform SAP Security analysis, SoD evaluation, and the technical changes (conceptual SU01/PFCG work).
- **Typical Owner**: SAP Security Analyst.
- **Entry Criteria**:
  - Analyst accepts the ticket from the **New** queue.
  - Ticket has sufficient basic information to begin analysis.
- **Exit Criteria** (one of):
  - Changes are ready and require approval → move to **Pending Approval**.
  - More details are needed from the business → move to **Pending Info**.
  - All required changes are completed and verified → move to **Resolved**.
- **Relevant Fields**:
  - `priority` guides sequencing and SLA urgency.
  - `sod_flagged` may change to `Yes` after role combination checks.
  - `approval_status` set to `Requested` if approvals are required.
  - `sla_breached` monitored for excessive time in this state.

---

### Pending Approval

- **Purpose**: Capture formal authorization before implementing or finalizing SAP access changes.
- **Typical Owner**: Business manager, application owner, or IT/Security lead (based on request type).
- **Entry Criteria**:
  - SoD review completed and access assessed as sensitive or conflicting.
  - Approval required for role adds, transfers with elevated access, firefighter access, or SoD exceptions.
- **Exit Criteria**:
  - `approval_status` updated to `Approved` or `Rejected`.
  - If approved, ticket returns to **In Progress** or advances to **Resolved** depending on whether technical work is already completed.
  - If rejected, analyst documents the outcome and resolves the ticket appropriately.
- **Relevant Fields**:
  - `approval_status` is the primary control (`Requested`, `Approved`, `Rejected`, `Escalated`).
  - `sod_flagged` remains visible to approvers for context.
  - `sla_breached` can switch to `Yes` if approval delays exceed SLA thresholds.

---

### Pending Info

- **Purpose**: Hold the ticket while required details are collected.
- **Typical Owner**: Requester or business contact, with SAP Security tracking.
- **Entry Criteria**:
  - Analyst identifies missing or inconsistent information (e.g., unclear job duties, missing supervisor, incomplete role list, missing termination date).
- **Exit Criteria**:
  - Required information is received and documented.
  - Ticket moves back to **In Progress** for continued work.
- **Relevant Fields**:
  - `priority` may be adjusted if business impact changes.
  - `sla_breached` handled per policy (e.g., paused or still counted, depending on how the organization measures SLA).
  - `sod_flagged` and `approval_status` remain unchanged until work resumes.

---

### Resolved

- **Purpose**: Record that SAP changes have been performed and the request is functionally complete.
- **Typical Owner**: SAP Security Analyst.
- **Entry Criteria**:
  - SAP updates are completed (user created/updated in SU01, roles assigned/removed in PFCG, firefighter ID activated/deactivated).
  - All changes logged in `access_changes.csv` with the appropriate ticket reference.
- **Exit Criteria**:
  - Requester confirms access is working as expected, or
  - Auto-close timer expires after a defined confirmation period.
  - If an issue is reported, ticket can transition back to **In Progress** and `reopened` is set accordingly.
- **Relevant Fields**:
  - `approval_status` is `Approved` where approval was required.
  - `sod_flagged` retained for later reporting and audit.
  - `reopened` remains `No` unless the ticket is moved back from **Resolved**.
  - `sla_breached` reflects the final SLA result.

---

### Closed

- **Purpose**: Mark the ticket as fully completed and freeze it for reporting and audit.
- **Typical Owner**: Service Desk automation or SAP Security Analyst.
- **Entry Criteria**:
  - Requester confirms completion, or
  - Auto-close period passes without further issues.
  - No outstanding technical or approval tasks remain.
- **Exit Criteria**:
  - **Closed** is a terminal state; further issues require a new ticket.
- **Relevant Fields**:
  - `reopened` indicates whether the ticket was reopened at any point before closure.
  - `sla_breached` shows SLA outcome for reporting.
  - `approval_status` and `sod_flagged` remain unchanged and serve as audit evidence.

---

## Priority and SLA Behavior

MedCare Supplies Inc. classifies SAP Security tickets to balance responsiveness and control:

- **High Priority**
  - Terminations and immediate lock user requests.
  - Firefighter access.
  - Critical SoD exceptions or access that directly affects financial reporting or patient safety.
  - Target resolution: **4–8 business hours**.
  - Tickets should move from **New** to **In Progress** immediately and remain in **Pending** states only as long as strictly required for mandatory approvals.

- **Medium Priority**
  - New hires, transfers, standard role adds/removes.
  - Target completion: **24–48 business hours**.
  - Approvals and information requests must still respect SLA timers.

SLA monitoring considers both time in each state and total ticket age. Tickets that remain too long in **New**, **In Progress**, or **Pending Approval** may flip `sla_breached = Yes` and should be escalated or re-prioritized. Analysts are expected to document delays and mitigation steps in ticket comments.

---

## SoD Checks and Approval Steps

Every access-changing request is evaluated against SoD policies represented in `data/sod_rules.csv`.

For **New Hire**, **Role Add**, **Transfer**, and **Firefighter Request** tickets:

- Proposed role sets are evaluated for conflicts.
- If a conflict or elevated risk is detected:
  - `sod_flagged` is set to `Yes`.
  - The ticket must pass through **Pending Approval** and be reviewed by the appropriate business manager and, when applicable, the SAP Security lead.
  - Approvers may require compensating controls or documented exceptions before approving.

For **Termination** and **Lock User** tickets:

- SoD analysis is typically not required because access is being removed.
- These tickets remain high priority and must be executed within the accelerated SLA window to demonstrate timely de-provisioning.

For **Firefighter** access:

- SoD review is mandatory.
- Approvals are required from both the functional owner and the security owner.
- Access is explicitly time-bound, and post-usage review must be logged for later compliance checks.

Approval status (`approval_status`) is a gating condition between **In Progress** and **Resolved** for high-risk access. No sensitive changes should be considered final without the appropriate approvals recorded.

---

## Example Ticket Flows

### 1. New Hire – AP Clerk (Medium Priority)

- **New → In Progress**  
  Analyst reviews HR onboarding details and validates the requested AP roles (`priority = Medium`, `sod_flagged = No` initially).
- **In Progress → Pending Approval**  
  Role add requires manager approval. SoD check confirms AP entry roles are appropriate; `approval_status = Requested`.
- **Pending Approval → In Progress**  
  AP manager approves and, if needed, confirms tasks; `approval_status = Approved`.
- **In Progress → Resolved**  
  Analyst creates the user conceptually in SU01, assigns `Z_FI_AP_CLERK` in PFCG, verifies access, and logs changes in `access_changes.csv`.
- **Resolved → Closed**  
  Business confirms successful login and access; if no response, ticket auto-closes after the configured confirmation period.

### 2. Termination – Lock User (High Priority)

- **New → In Progress**  
  Analyst immediately starts work due to high priority (`priority = High`).
- **In Progress → Resolved**  
  User is locked in SU01, validity dates updated, and access changes logged; SoD is not needed as access is being removed.
- **Resolved → Closed**  
  HR confirms the termination is complete and no reactivation is required. Timely closure supports termination-control evidence for auditors.

### 3. Firefighter Request (High Priority with SoD)

- **New → In Progress**  
  Analyst validates the emergency justification and impact (`priority = High`).
- **In Progress → Pending Approval**  
  Assignment of `Z_FIRE_FIGHTER` triggers SoD flag; `sod_flagged = Yes`, `approval_status = Requested`. Approvals requested from functional manager and security lead.
- **Pending Approval → In Progress**  
  Required approvals received; `approval_status = Approved`. Analyst prepares temporary firefighter assignment with strict validity.
- **In Progress → Resolved**  
  Firefighter ID is activated, validity and controls configured, and usage expectations documented. Changes logged for later review.
- **Resolved → Closed**  
  Business confirms the emergency task is complete. Firefighter usage logs (outside this document) are referenced for subsequent compliance review.

---

## Relation to Metrics and Audit Evidence

Ticket states and timestamps stored in `data/tickets.csv` are the foundation for:

- **Operational metrics** (via `ticket_metrics.py`):
  - Ticket volume by type and priority.
  - SLA compliance rates.
  - Reopen and SoD-flagged ticket rates.
- **Audit evidence**:
  - Proof that terminations and lock requests are processed promptly.
  - Evidence that high-risk access and SoD exceptions are reviewed and approved.
  - Traceability from approvals to actual access changes logged in `access_changes.csv`.

This lifecycle defines the expected behavior that metrics and audits validate, ensuring MedCare Supplies Inc. maintains controlled, traceable SAP Security operations in the simulator.
