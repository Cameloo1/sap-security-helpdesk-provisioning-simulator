# SAP Security Provisioning Runbook

## Purpose

This runbook defines step-by-step procedures for handling SAP Security provisioning tickets in the MedCare Supplies Inc. S/4HANA environment (simulated). It aligns day-to-day SAP Security help desk work with the project’s RBAC and SoD controls and ensures every change is executed, approved, and documented in an audit-ready manner.

## Scope & Assumptions

- Applies to SAP S/4HANA user provisioning and access changes handled by the SAP Security help desk.
- Covers the following ticket types:
  - New Hire
  - Role Add
  - Role Remove
  - Transfer (department or job change)
  - Lock User (termination, leave, or security incident)
  - Unlock User
  - Firefighter Request
- Procedures mirror real-world operations but are implemented using the simulator’s datasets and documentation.
- SAP transactions referenced conceptually:
  - `SU01` – User maintenance (create/change/lock/unlock)
  - `PFCG` – Role maintenance and assignment validation
  - (`SU10`, `SUIM`, `GRAC_SPM` or equivalents may be referenced for context but are not simulated directly.)
- Assumes tickets originate in a system similar to ServiceNow/Jira, with fields modeled in `data/tickets.csv`.

---

## Common Concepts and Controls

### RBAC and Role Catalog

- Business roles are defined in `data/roles.csv` and map business tasks to SAP authorizations (e.g., AP Clerk, AP Manager, Buyer, HR Admin, Basis Admin).
- Roles must be assigned based on:
  - Department
  - Job function
  - Approved request scope
- Use template users or baseline profiles only when:
  - The job match is confirmed.
  - The template is documented as approved.
- Avoid cloning another user’s access without validating business need and SoD impact.

### SoD Rules

- SoD rules in `data/sod_rules.csv` define conflicting role combinations, including examples such as:
  - AP entry vs AP approval (e.g., `Z_FI_AP_CLERK` vs `Z_FI_AP_MANAGER`)
  - AR entry vs AR approval
  - Basis admin vs Security admin
  - Business roles vs `Z_FIRE_FIGHTER`
  - HR administration vs payroll
- Mandatory SoD checks for:
  - New Hire
  - Role Add
  - Transfer
  - Firefighter Request
- Role Remove requests should be reviewed to ensure:
  - Previously identified conflicts are resolved.
- If a SoD conflict is detected:
  - Adjust the requested role set to remove the conflict, **or**
  - Obtain a documented, approved exception (including compensating controls) before proceeding.

### Approvals

- `approval_status` in `data/tickets.csv` tracks approval outcomes.
- Typical approvers:
  - Line/functional manager for business roles.
  - Application/module owner for specialized or sensitive roles.
  - SAP Security lead for firefighter access and highly privileged roles (`Critical` in `roles.csv`).
- Do not implement high-risk access without:
  - Clear business justification.
  - Recorded approval linked to the ticket (email, workflow ID, or approval note).

### Ticket Lifecycle

- Standard lifecycle:  
  `New → In Progress → Pending Approval → Pending Info → Resolved → Closed`
- Provisioning actions occur primarily in:
  - **In Progress** (initial analysis, SoD check, preparation)
  - **Pending Approval** (awaiting approval for sensitive access)
- A ticket should move to:
  - **Resolved** only after SAP changes and evidence logging are complete.
  - **Closed** after user and/or business owner confirms access is working as expected or after an auto-close period.

### Evidence & Audit Trail

- Every ticket must contain:
  - Summary of requested change.
  - Approvals (who, when, how).
  - SoD result (no conflict / mitigated / exception approved).
  - High-level SAP actions performed.
- Every access change must be reflected in `data/access_changes.csv` (simulated change log) with:
  - `ticket_id`
  - `user_id`
  - `change_type` (AddRole, RemoveRole, StatusChange)
  - `role_id` (if applicable)
  - `old_value`, `new_value`
  - `changed_at`
- This documentation supports:
  - Internal audits
  - External audits
  - Reporting defined in `audit_evidence_pack.md`

---

## Detailed Procedures by Request Type

### New Hire

#### Objective

Provision a new employee or contractor with initial SAP access aligned to their department, job role, and start date.

#### Inputs & Preconditions

- Ticket includes:
  - New user details (name, employee ID/personnel number, email).
  - Department and job title.
  - Start date.
  - Requested roles **or** reference template user.
- Manager approval attached or clearly referenced (email, workflow approval).
- HR onboarding confirmation that the employee is active and start date is valid.

#### SoD & Approval Checks

- Run SoD assessment on the **proposed role set** using the logic behind `data/sod_rules.csv`.
- Verify:
  - No AP entry + AP approval combination for new AP users.
  - No AR entry + AR approval combination.
  - No Basis/Security admin conflicts.
  - No business role + firefighter conflict for standard users.
- Required approvals:
  - Line manager for all new hires.
  - Application owner or SAP Security lead for high/critical roles.
- If a conflict exists:
  - Propose alternate roles or split duties.
  - If business insists, document an SoD exception including:
    - Risk description.
    - Compensating controls.
    - Approvers (business owner + SAP Security lead).

#### SAP Actions (Conceptual SU01/PFCG Steps)

1. In `SU01`, create a new user, preferably by copying from an approved template (e.g., `AP_TEMPLATE`, `AR_TEMPLATE`, `PROC_TEMPLATE`).
2. Maintain:
   - **Address**: name, email, communication details.
   - **Logon Data**: user type (Dialog), password rules, lock status.
   - **Defaults**: default printer, language, date format.
   - **Parameters**: company code, plant, or other relevant parameters.
3. On the **Roles** tab:
   - Assign only the approved roles from the ticket.
   - Set **validity start date** to the employee’s start date.
   - Leave **validity end date** blank unless a fixed contract end date is known.
4. In `PFCG`:
   - Verify that the roles in question are correctly configured and active.
5. Save the user and, if allowed by policy, perform a quick test login in a non-production environment to confirm the account is usable.

#### Ticket Updates and Evidence

- Comment example:  
  `Created user U1234 in SU01 via template AP_TEMPLATE. Assigned Z_FI_AP_CLERK (valid from 2025-01-03). SoD check: no conflicts found. Manager approval: Jane Smith (email 2024-12-15).`
- Create corresponding entries in `access_changes.csv`:
  - `change_type = AddRole`
  - `old_value = ""`, `new_value = "Assigned"`
- Set ticket to **Resolved** once provisioning and logging are complete.
- Move to **Closed** after user/manager confirms access or after standard auto-close period.

#### Common Pitfalls & Notes

- Assigning manager-level roles (e.g., `Z_FI_AP_MANAGER`) to clerks by mistake.
- Using the wrong template user and copying unnecessary access.
- Forgetting to align validity start date to the actual hire date.
- Not capturing SoD exceptions formally when conflicts are accepted.
- Omitting email and communication data, causing login or user lookup issues.

---

### Role Add

#### Objective

Grant additional SAP role(s) to an existing user to support expanded or new responsibilities.

#### Inputs & Preconditions

- Ticket specifies:
  - `user_id`
  - Requested role(s)
  - Business justification
  - Manager approval
- Confirm that the role is not already assigned and that it is allowed for the user’s department and job.

#### SoD & Approval Checks

- Evaluate requested roles against:
  - Current roles in `user_role_assignments.csv`.
  - SoD rules in `sod_rules.csv`.
- Required approvals:
  - Line manager for standard roles.
  - Application owner and SAP Security lead for high/critical roles or SoD-sensitive roles.
- If a conflict is detected:
  - Suggest alternative roles where possible.
  - If unavoidable, document an SoD exception and compensating controls.

#### SAP Actions (Conceptual SU01/PFCG Steps)

1. In `SU01`, display the target user and open the **Roles** tab.
2. Add the approved role(s) with:
   - Validity start date (immediate or specified).
   - Validity end date for temporary assignments.
3. In `PFCG`, confirm:
   - The role is active and correctly generated.
   - No unexpected menu or profile issues.
4. If the environment uses transports for role assignments, note the transport step in the ticket (simulated in documentation).

#### Ticket Updates and Evidence

- Comment example:  
  `Added Z_MM_BUYER to U2345 effective 2025-01-10. SoD review completed; no conflicts. Approval: Procurement Manager (SNOW approval #INC12345).`
- Record the change in `access_changes.csv` as `AddRole`.
- Ensure `approval_status` is updated in `tickets.csv` as Approved.
- Set ticket to **Resolved** after validation and evidence logging.

#### Common Pitfalls & Notes

- Duplicating roles that are already assigned.
- Not setting end dates for temporary or project-based access.
- Ignoring dependent roles (e.g., derived roles or required technical roles).
- Failing to update SoD status or document exception rationale.
- Not informing the requester about additional steps such as job scheduling or variant maintenance.

---

### Role Remove

#### Objective

Remove SAP role(s) that are no longer required due to job changes, cleanups, or audit-driven remediation.

#### Inputs & Preconditions

- Ticket includes:
  - `user_id`
  - Role(s) to remove
  - Effective date
  - Business justification (e.g., role no longer needed, audit finding)
- Approval from manager or compliance/audit, especially if removal was triggered by an audit.

#### SoD & Approval Checks

- Verify that:
  - The removal does not break any required controls or processes.
  - Previously flagged SoD conflicts are resolved once removal is completed.
- Confirm approvals for audit-driven removals.

#### SAP Actions (Conceptual SU01/PFCG Steps)

1. In `SU01`, display the user and open the **Roles** tab.
2. Remove the specified role(s) or adjust role validity end date to the effective date.
3. Verify that remaining roles still align with the user’s current responsibilities.
4. Save changes and note any conceptual transport requirements if applicable.

#### Ticket Updates and Evidence

- Comment example:  
  `Removed Z_FI_AP_MANAGER from U3456 effective 2024-12-01 per AP Director request. Remaining Z_FI_AP_CLERK access verified. Approval: AP Director (email 2024-11-28).`
- Update `access_changes.csv` with `change_type = RemoveRole`.
- Confirm with requester that access removal is complete.
- Transition ticket to **Resolved** and then **Closed**.

#### Common Pitfalls & Notes

- Removing the wrong role (verify role ID and description against `roles.csv`).
- Forgetting to remove related temporary or firefighter roles.
- Not documenting the post-removal access state.
- Failing to close out audit findings tied to the removal.
- Leaving ticket open after changes are completed.

---

### Transfer

#### Objective

Adjust a user’s SAP access when they move between departments, cost centers, or job roles.

#### Inputs & Preconditions

- Ticket includes:
  - Current and new department/job.
  - Effective transfer date.
  - Required target role set.
  - Approvals from:
    - Current manager (where policy requires).
    - New manager.
- Business justification describing new responsibilities.

#### SoD & Approval Checks

- Build the target role set (remove old roles, add new ones).
- Run SoD assessment against the **final** role set using `sod_rules.csv`.
- Obtain:
  - Receiving manager’s approval.
  - Application owner/SAP Security lead approval for high/critical roles.
- Address conflicts:
  - By removing conflicting roles, or
  - Documenting SoD exceptions if unavoidable.

#### SAP Actions (Conceptual SU01/PFCG Steps)

1. In `SU01`:
   - Update organizational data (department, cost center) if modeled in user master.
2. On the **Roles** tab:
   - Set end dates for roles tied to the old department/job.
   - Add roles for the new department/job with start dates matching transfer date.
3. In `PFCG`:
   - Validate that new role combinations are appropriate for the new function.
4. Review user-specific parameters (e.g., company code, plant) and adjust to match new assignment.

#### Ticket Updates and Evidence

- Comment example:  
  `Transferred U4567 from AP to AR effective 2025-02-01. Removed Z_FI_AP_CLERK and assigned Z_FI_AR_CLERK. SoD check completed; no conflicts. Approvals: AP Manager (email 2025-01-15), AR Manager (workflow approval).`
- Log both `RemoveRole` and `AddRole` operations in `access_changes.csv`.
- Confirm with receiving manager that access supports the new role.
- Mark ticket **Resolved** → **Closed** after confirmation.

#### Common Pitfalls & Notes

- Leaving old department roles active and creating SoD conflicts.
- Not aligning validity dates, causing access overlap or gaps.
- Forgetting to update organizational fields and parameters.
- Missing approval from either old or new manager.
- Not re-checking SoD after building the final role set.

---

### Lock User

#### Objective

Promptly lock a SAP user account due to termination, leave of absence, or a security incident.

#### Inputs & Preconditions

- Ticket contains:
  - `user_id`
  - Termination/leave/incident date and reason.
  - Requester (typically HR or Security).
- High priority for terminations and security incidents.

#### SoD & Approval Checks

- No SoD analysis required; focus is on fast access removal.
- Validate:
  - Request originates from HR or Security.
  - Any incident context is understood sufficiently to lock immediately.

#### SAP Actions (Conceptual SU01 Steps)

1. In `SU01`, display the user and:
   - Lock the user on the **Logon Data** tab.
2. Optionally set validity end date to the termination date.
3. For high-risk terminations or incidents:
   - Consider immediate removal of critical roles (e.g., admin or firefighter roles).
4. Record lock time and actions taken.

#### Ticket Updates and Evidence

- Comment example:  
  `Locked user U5678 in SU01 at 2025-01-12 09:35 CT per HR termination request. Roles will be reviewed for removal as part of exit process. Approval: HR Business Partner (SNOW request HR-2025-0012).`
- Log a `StatusChange` in `access_changes.csv`.
- Confirm with HR that lock is complete.
- Move ticket to **Resolved** and then **Closed** once acknowledged.

#### Common Pitfalls & Notes

- Delayed response resulting in SLA breach and risk exposure.
- Locking without documenting exact timestamp and reason.
- Failing to plan role removal (especially for privileged users).
- Not coordinating with related downstream systems (conceptual note).
- Leaving ticket open after lock is validated.

---

### Unlock User

#### Objective

Restore access for a user whose account was locked due to leave or resolved security investigation.

#### Inputs & Preconditions

- Ticket specifies:
  - `user_id`
  - Reason for unlock.
  - Confirmation that the reason for lock is fully resolved.
  - Approval from manager and/or Security for unlock.
- No outstanding HR or compliance hold.

#### SoD & Approval Checks

- Confirm that:
  - No new SoD conflicts have been introduced by interim changes.
  - Any temporary roles granted during lock period are addressed.
- Ensure approvals are explicit for unlock.

#### SAP Actions (Conceptual SU01 Steps)

1. In `SU01`, unlock the user on the **Logon Data** tab.
2. Reset password per policy and ensure user is informed of new login procedure.
3. Verify:
   - Validity dates are correct.
   - Roles still reflect intended access only (no unexpected additions).

#### Ticket Updates and Evidence

- Comment example:  
  `Unlocked user U6789 in SU01 on 2025-01-20 after HR confirmed return from leave. Password reset performed and user identity verified. Approval: Line Manager (email 2025-01-19).`
- Log `StatusChange` in `access_changes.csv`.
- Ask user to confirm successful login.
- Close ticket after confirmation.

#### Common Pitfalls & Notes

- Unlocking before incident/HR case is fully resolved.
- Not resetting password or validating identity.
- Overlooking SoD conflicts introduced during lock period.
- Missing documentation for approvals.
- Leaving ticket in Resolved without user confirmation.

---

### Firefighter Request

#### Objective

Provide temporary emergency access using a firefighter ID or firefighter role to support urgent troubleshooting or critical business operations.

#### Inputs & Preconditions

- Ticket includes:
  - User or firefighter ID.
  - Business justification describing the emergency.
  - Start/end time for requested firefighter window.
  - Approvals from:
    - Functional owner.
    - SAP Security lead.
- Confirmation that:
  - Standard roles cannot address the requirement in time.

#### SoD & Approval Checks

- Firefighter assignments are inherently SoD-sensitive:
  - Treat any firefighter role (`Z_FIRE_FIGHTER`) as `Critical`.
- Required approvals:
  - Functional owner, SAP Security lead, and Basis/SAP technical lead (conceptually).
- Document:
  - Which SoD risks are temporarily accepted.
  - Compensating controls (e.g., post-usage log review, dual-control approval).

#### SAP Actions (Conceptual Steps)

1. In `SU01`:
   - Either assign the firefighter role (e.g., `Z_FIRE_FIGHTER`) to the user, **or**
   - Activate a dedicated firefighter ID and link it to the requesting user per internal policy.
2. Strictly set validity window:
   - Validity start and end aligned to the emergency period.
3. Ensure logging/monitoring is enabled (conceptually via:
   - Firefighter cockpit,
   - SUIM reports,
   - or GRC tooling).
4. Communicate:
   - Scope of access.
   - Expected actions.
   - Logging and review requirements to the user.

#### Ticket Updates and Evidence

- Comment example:  
  `Granted firefighter access for U7890 via ID FF_AP01 from 2025-02-05 14:00 to 2025-02-05 18:00 for month-end corrections. Approvals: AP Director and SAP Security Lead (emails attached). Logs scheduled for post-usage review on 2025-02-06.`
- Log firefighter role assignment in `access_changes.csv` with:
  - `change_type = AddRole`
  - Validity start/end reflecting the emergency window.
- After expiry:
  - Confirm role removal / firefighter deactivation.
  - Record log review and any findings in the ticket.
- Close ticket only after:
  - Access is removed.
  - Log review is documented.

#### Common Pitfalls & Notes

- Leaving firefighter access active beyond approved window.
- Proceeding without dual approval.
- Not documenting SoD risk and compensating controls.
- Failing to perform or document post-usage log review.
- Using firefighter access for non-emergency tasks.

---

## Quality and Performance Expectations

### Accuracy

- Role assignments must always align to:
  - Verified department.
  - Documented job function.
  - Approved access scope.
- All SoD outcomes must be explicitly referenced in the ticket:
  - “No conflict found”
  - “Conflict mitigated by role change”
  - “Exception approved by [Name] on [Date]”
- Every change recorded in `access_changes.csv` must map to a valid ticket.

### SLA Adherence

- High priority (e.g., terminations, firefighter requests):
  - Target resolution within **4–8 business hours**.
- Medium priority (e.g., new hires, transfers, standard role changes):
  - Target resolution within **24–48 business hours**.
- Monitor SLA performance via metrics generated by the analytics scripts and escalate when SLA performance degrades.

### Peer Review / 4-Eyes Principle

- For high-risk access, SoD exceptions, and firefighter assignments:
  - Seek peer or SAP Security lead review before resolving.
  - Document the reviewer and date in ticket comments.

---

## Relationship to Other Project Artifacts

- `docs/helpdesk_sop.md`  
  Defines overall governance, ticket handling expectations, and SLA policies; this runbook implements the provisioning portion of that SOP.

- `docs/rbac_model.md` and `data/roles.csv`  
  Provide the authoritative role catalog and mapping from business tasks to SAP roles used in all provisioning decisions.

- `data/sod_rules.csv` and `src/ticket_sod_checker.py`  
  Define and operationalize the SoD rules applied to New Hire, Role Add, Transfer, and Firefighter Request tickets.

- `data/access_changes.csv` and analytics scripts in `src/`  
  Capture and summarize provisioning actions, critical access changes, and support audit reports used in `audit_evidence_pack.md`.

Following this runbook ensures that:

- Tickets are processed consistently and traceably.
- SoD risks are identified, mitigated, or explicitly accepted with documentation.
- SAP Security provisioning activities are fully supported by evidence for internal and external audits within this simulator.
