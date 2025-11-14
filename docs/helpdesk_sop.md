# SAP Security Help Desk SOP

This Standard Operating Procedure (SOP) defines how SAP S/4HANA security tickets are handled for MedCare Supplies Inc., a medical supplies distributor using FI, MM, SD, HR, and Basis/Security modules. It documents the steps to intake, triage, prioritize, execute, document, and close tickets in the simulated help desk environment.

The SOP covers analyst activities end to end, including approvals, segregation-of-duties (SoD) checks, evidence capture, and metrics review, to ensure consistent, controlled, and audit-ready operations.

---

## Scope and Responsibilities

### Systems in Scope

- SAP S/4HANA (FI, MM, SD, HR, Basis/Security landscapes and business clients)

### Request Types in Scope

- New Hire  
- Role Add  
- Role Remove  
- Transfer  
- Lock User  
- Unlock User  
- Firefighter Request  

### Roles and Responsibilities

**SAP Security Analyst / Help Desk**

- Perform ticket intake, triage, and lifecycle management  
- Execute SAP user and role maintenance (SU01, PFCG) within policy and SoD constraints  
- Record actions, approvals, and SoD results in tickets and access logs  

**IT / Basis**

- Support platform-level access (e.g., firefighter IDs, background jobs)  
- Implement system or transport changes required for certain access changes  
- Assist with emergency escalations or outages that block ticket resolution  

**Business Owner / Manager**

- Approve access changes and exceptions for their functional area  
- Provide complete business justification and missing ticket information  
- Validate that resolved tickets meet business needs and confirm completion  

---

## Ticket Types and Priorities

### Ticket Types

**New Hire**  
- Scenario: Provision initial SAP access for a new employee or contractor.  
- Default Priority: Medium.  
- Typical Requester: HR or hiring manager.

**Role Add**  
- Scenario: Grant additional roles for expanded responsibilities.  
- Default Priority: Medium.  
- Typical Requester: Functional manager or process owner.

**Role Remove**  
- Scenario: Remove roles when responsibilities change or as part of access cleanup.  
- Default Priority: Medium (High if critical access must be removed immediately).  
- Typical Requester: Manager or compliance.

**Transfer**  
- Scenario: Move a user between departments or cost centers with corresponding access changes.  
- Default Priority: Medium.  
- Typical Requester: HR or current/new manager.

**Lock User**  
- Scenario: Immediately lock a user due to termination, offboarding, or security incident.  
- Default Priority: High.  
- Typical Requester: HR, security, or manager.

**Unlock User**  
- Scenario: Restore access after resolution of the lock reason.  
- Default Priority: Medium (High if the user blocks business-critical work).  
- Typical Requester: Manager or user via Service Desk.

**Firefighter Request**  
- Scenario: Grant temporary emergency access to privileged roles.  
- Default Priority: High.  
- Typical Requester: Business owner with Basis/Security coordination.

### Priority Definitions

- **High**  
  - Terminations, lock user actions, firefighter access, critical SoD or financial-impact issues.  
  - Target resolution: 4–8 business hours.

- **Medium**  
  - Standard provisioning (new hires, transfers, routine role adds/removes).  
  - Target resolution: 24–48 business hours.

- **Low**  
  - Informational or minor non-urgent requests (e.g., documentation updates).  
  - Target resolution: 3–5 business days.

---

## Ticket Lifecycle

Tickets follow this lifecycle:

> **New → In Progress → Pending Approval → Pending Info → Resolved → Closed**

### State Definitions

**New**  
- Owner: SAP Security queue.  
- Entry: Ticket created with minimum data (requester, user, request type, priority).  
- Exit: Analyst validates intake data and moves ticket to In Progress.

**In Progress**  
- Owner: Assigned SAP Security Analyst.  
- Entry: Analyst begins analysis and technical work.  
- Exit:  
  - Work completed → move to Resolved, or  
  - Approvals required → move to Pending Approval, or  
  - Information missing → move to Pending Info.

**Pending Approval**  
- Owner: Business owner, manager, or SAP Security lead.  
- Entry: Role/authorization change requires documented approval and SoD validation.  
- Exit: Approval (Approved/Rejected) captured and recorded in the ticket; ticket returns to In Progress or is closed if rejected.

**Pending Info**  
- Owner: Requester or business contact.  
- Entry: Required details are missing, inconsistent, or unclear.  
- Exit: Information supplied; ticket returns to In Progress.

**Resolved**  
- Owner: SAP Security Analyst.  
- Entry: SAP changes executed, logs updated, and the request is functionally satisfied.  
- Exit: Requester confirms resolution or auto-close timer expires; move to Closed.

**Closed**  
- Owner: Service Desk automation or SAP Security Analyst.  
- Entry: Resolution confirmed or auto-close reached with full documentation.  
- Exit: Terminal state; any further work requires a new ticket.

### Lifecycle Summary

- Capture complete intake details and validate the request.  
- Move tickets into In Progress promptly based on priority.  
- Perform RBAC and SoD checks before making access changes.  
- Obtain and record approvals for sensitive access.  
- Execute SAP changes and record all access modifications in `access_changes.csv`.  
- Communicate completion to the requester and capture confirmation.  
- Close tickets and ensure that metrics and evidence artifacts are updated.

---

## Ticket Intake and Triage

### Mandatory Fields to Verify

- SAP user ID or HR personnel number  
- Department, manager, and requester contact  
- Request type (New Hire, Role Add, etc.)  
- Business justification or clear description of the need  
- Requested roles or description of tasks to be enabled  

### Triage Steps

- Validate that all mandatory information is present.  
  - If missing, move ticket to Pending Info and send a standard clarification message (see `docs/communication_templates.md`).  
- Confirm request type; adjust if the ticket mixes scenarios (e.g., Transfer plus Role Add).  
- Validate priority against business impact; escalate to High for terminations, security incidents, or time-sensitive issues.  
- Check for related tickets on the same user to avoid duplicate or conflicting work.  
- Assign the ticket to an analyst and move it to In Progress once triage is complete.

---

## Workflow by Request Type

### 6.1 New Hire

- **Inputs Required**  
  Start date, user details, department, manager approval, target role set.

- **Pre-Checks**  
  - Confirm manager approval and cost center.  
  - Validate that requested roles match the job profile.

- **SoD / RBAC Checks**  
  - Compare roles against `data/roles.csv`.  
  - Check SoD rules to avoid clerk/manager combinations or conflicting roles.

- **Implementation Steps**  
  - In SU01, create or copy the user from a template user.  
  - Maintain logon data, user group, validity dates, and communication data.  
  - Assign roles in PFCG with appropriate validity.  
  - Perform basic access verification if feasible (e.g., test logon or role menu).

- **Documentation**  
  - Record template used, roles assigned, approvals, and SoD result.  
  - Log changes to `access_changes.csv` with timestamp and ticket ID.

- **Closure**  
  - After confirmation from the requester or successful first login, move to Resolved and then Closed.

---

### 6.2 Role Add

- **Inputs Required**  
  User ID, specific roles requested, business justification, manager approval.

- **Pre-Checks**  
  - Confirm requester authority.  
  - Review current access to understand impact and avoid redundancy.

- **SoD / RBAC Checks**  
  - Evaluate requested roles against SoD rules; set `sod_flagged = Yes` if a conflict exists.  

- **Implementation Steps**  
  - Use PFCG/SU01 to assign roles with appropriate validity dates.  
  - Ensure roles are consistent with RBAC policy (no admin roles for business users, etc.).

- **Documentation**  
  - Record roles added, approvals, SoD decision, and any compensating controls.  
  - Update `access_changes.csv` for each role added.

- **Closure**  
  - Confirm the user can perform the required tasks without excessive access.  
  - Move ticket to Resolved, then Closed.

---

### 6.3 Role Remove

- **Inputs Required**  
  User ID, roles to remove, effective date, justification.

- **Pre-Checks**  
  - Confirm authorization to request removal.  
  - Validate that duties have changed or the access is no longer required.

- **SoD / RBAC Checks**  
  - Identify if the removal resolves a previously known SoD conflict; note this in the ticket.

- **Implementation Steps**  
  - Remove roles or shorten their validity in SU01/PFCG.  
  - Review composite or derived roles to ensure clean removal.

- **Documentation**  
  - Record roles removed, date, reason, and resulting access posture.  
  - Update `access_changes.csv` entries for each role removed.

- **Closure**  
  - Confirm there is no negative impact to current duties.  
  - Close the ticket once verified.

---

### 6.4 Transfer

- **Inputs Required**  
  New department, manager, effective date, current and target role sets.

- **Pre-Checks**  
  - Confirm approvals from relevant managers (originating and receiving, as required).  

- **SoD / RBAC Checks**  
  - Remove roles not needed in the new function.  
  - Validate the resulting role combination against SoD rules.

- **Implementation Steps**  
  - Update organizational assignment data in SU01 as needed.  
  - Remove obsolete roles and assign new roles with proper validity.  
  - Adjust any location-specific or company-code-specific restrictions.

- **Documentation**  
  - Record old vs. new roles, approvals, and SoD outcome.  
  - Log all role changes to `access_changes.csv`.

- **Closure**  
  - Confirm the user can perform new duties and no legacy access remains.  
  - Move to Resolved and Closed.

---

### 6.5 Lock User

- **Inputs Required**  
  User ID, termination or incident reference, effective date/time.

- **Pre-Checks**  
  - Confirm authenticity and urgency (termination notice, incident ticket).  

- **SoD / RBAC Checks**  
  - Not required for locking, but note if the user held critical or admin roles.

- **Implementation Steps**  
  - Lock the user immediately in SU01.  
  - Remove or expire roles if directed by policy or HR.  

- **Documentation**  
  - Record lock reason, effective timestamp, and any follow-up actions.  
  - Update `access_changes.csv` as roles are removed.

- **Closure**  
  - Apply High-priority SLA; confirm with HR or security that lock is complete.  
  - Move ticket from Resolved to Closed.

---

### 6.6 Unlock User

- **Inputs Required**  
  User ID, justification, confirmation that original issue is resolved, approvals.

- **Pre-Checks**  
  - Review reason for prior lock.  
  - Verify conditions for unlock (e.g., investigation closed, password reset).

- **SoD / RBAC Checks**  
  - Verify that no new roles are being added without separate approval and SoD review.

- **Implementation Steps**  
  - Unlock the user in SU01 and reset password as required.  
  - Confirm that additional security controls (e.g., MFA) are still enforced.

- **Documentation**  
  - Record unlock reason, approvals, and reference to original lock ticket.  

- **Closure**  
  - Confirm that access works as expected and the risk is addressed.  
  - Close the ticket.

---

### 6.7 Firefighter Request

- **Inputs Required**  
  User ID or firefighter ID, specific task or issue, start/end time, approvals.

- **Pre-Checks**  
  - Confirm emergency nature and that normal access cannot support the task.  
  - Ensure approvals from both business owner and SAP Security/Basis.

- **SoD / RBAC Checks**  
  - Mandatory SoD review; mark ticket as SoD-sensitive and reference `data/sod_rules.csv`.

- **Implementation Steps**  
  - Assign firefighter role (e.g., `Z_FIRE_FIGHTER`) with strict validity.  
  - Ensure logging/monitoring is enabled for all firefighter activity.

- **Documentation**  
  - Record approvals, duration, tasks to be performed, and plan for post-usage log review.  
  - Update `access_changes.csv` for firefighter assignment and removal.

- **Closure**  
  - After emergency work is completed and logs reviewed, revoke firefighter access.  
  - Document review outcome and close the ticket.

---

## SLA Targets and Performance Metrics

### SLA Targets

- **High Priority**: Resolve within 4–8 business hours.  
- **Medium Priority**: Resolve within 24–48 business hours.  
- **Low Priority**: Resolve within 3–5 business days.  

### Measurement

- SLA compliance and resolution times are tracked in `data/tickets.csv`.  
- `src/ticket_metrics.py` generates weekly summaries (`ticket_metrics_summary.md`) broken down by ticket type and priority.

### Key Metrics Monitored Weekly

- Total ticket volume by type and priority  
- Average resolution time by ticket type and priority  
- SLA compliance percentage  
- Ticket reopen rate  
- Percentage of tickets flagged for SoD review  

### Weekly Metrics Review

- The SAP Security lead reviews `ticket_metrics_summary.md`, SoD metrics, and backlog.  
- If SLA performance drops or reopen rates increase, the lead initiates corrective actions (training, process adjustment, staffing changes).  
- Actions and follow-ups are documented and revisited at the next review.

---

## SoD and Approval Considerations

- New Hire, Role Add, Transfer, and Firefighter Request tickets must be evaluated against SoD rules in `data/sod_rules.csv`.  
- Manager approval must be recorded before provisioning sensitive access.  
- When a SoD conflict is detected:
  - Set `sod_flagged = Yes` on the ticket.  
  - Document risk description, compensating controls, and approval details.  
  - Do not close the ticket until the exception is approved by the appropriate authority (business owner plus SAP Security lead or compliance).

- `src/ticket_sod_checker.py` is run on a scheduled basis to:
  - Identify SoD-sensitive tickets.  
  - Produce `sod_ticket_summary.md` for review and audit support.

- Firefighter requests require dual approval (functional and security) and a post-usage log review before closure.

---

## Documentation and Audit Evidence

- Each ticket must record: requester, user, request type, justification, approvals, technical actions, SoD decisions, and final confirmation.  
- All access changes executed in SAP must be captured in `data/access_changes.csv` with ticket references, role IDs, change type, and timestamps.  

Key evidence artifacts:

- `ticket_metrics_summary.md` – SLA and throughput metrics  
- `access_change_summary.md` – critical role and access change metrics  
- `sod_ticket_summary.md` – SoD-flagged tickets and exceptions  
- `audit_evidence_pack.md` – compiled guidance on how to answer common audit requests  

This documentation supports proof of timely terminations, controlled provisioning, formal approvals, and SoD-aware access decisions.

---

## Escalation and Exceptions

### Escalation Path

- Escalate to SAP Security lead when:
  - SLA targets are at risk,  
  - Approvals are blocked, or  
  - Requests conflict with policy or known SoD rules.  

- Engage Basis for:
  - System-level issues, transports, or firefighter tooling problems.  

- Notify compliance or internal audit when:
  - SoD exceptions are frequent or poorly justified, or  
  - Suspicious activity is detected in access or firefighter logs.

### Exception Handling

- For any policy or SoD exception:
  - Document business justification, duration, and compensating controls.  
  - Obtain required approvals before implementation.  
  - Ensure exceptions are time-bound and reviewed before expiration.  
  - Revoke temporary access automatically when the exception expires.

---

## Maintenance of this SOP

- **Review Cadence**: At least annually, or after major process, system, or audit findings.  
- **Owner**: SAP Security lead is responsible for maintaining and approving SOP changes.  
- **Communication**: Updates are distributed via Service Desk announcements and team meetings. Analysts must acknowledge and follow the latest version.

This SOP is the baseline for consistent, controlled, and audit-ready SAP Security help desk operations within the simulator.  
