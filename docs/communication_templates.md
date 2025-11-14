# Standard Communication Templates – SAP Security

These templates standardize how the SAP Security team communicates with requesters, approvers, and managers regarding SAP S/4HANA access. Analysts should update bracketed placeholders and specifics as needed while keeping the tone professional and consistent.

---

### 1. Clarification Request – Incomplete Access Request

**When to use:** The ticket does not contain enough information to determine appropriate access or SoD impact.

Hello [Requester Name],

Thank you for submitting ticket [Ticket ID] for [User Name]. To complete the SAP access review, we still need the following details:

- Department / business unit:
- Job responsibilities that require SAP access:
- Specific SAP role(s) or transaction(s) requested:
- Effective date or project timeline:

Once this information is provided, we will resume processing the request and perform the required SoD checks. Please reply to this message or update the ticket with the missing details.

Regards,  
[Analyst Name]  
SAP Security Help Desk

---

### 2. Approval Request – Business Role Assignment

**When to use:** Formal approval is required from a manager or application owner before provisioning.

Hello [Approver Name],

Ticket [Ticket ID] requests SAP access for [User Name] in the [Department] team. The requested role(s) are:

- [Role Name] – [Brief description]

Please confirm that this access aligns with the user’s responsibilities and approve or reject the request in the ticket workflow. We will proceed once your approval is recorded.

If you have any questions about the role contents or related SoD controls, let us know.

Thank you,  
[Analyst Name]  
SAP Security Help Desk

---

### 3. Access Granted Notification

**When to use:** Confirm that requested access has been provisioned.

Hello [Requester Name],

Access for ticket [Ticket ID] has been provisioned for [User Name]. Summary:

- Roles added: [Role List]
- Effective date: [Date]
- SoD review outcome: [No conflict / Exception documented]

Please have the user log in to SAP S/4HANA to confirm access. If additional changes are needed, reply to the ticket so we can review. Audit and access change records have been updated.

Regards,  
[Analyst Name]  
SAP Security Help Desk

---

### 4. Access Denied – SoD Conflict Identified

**When to use:** Requested access conflicts with established SoD rules and cannot proceed without mitigation.

Hello [Requester Name],

During the SoD review for ticket [Ticket ID], we identified a conflict between the requested access and the existing roles held by [User Name]:

- Conflict: [Conflict Name] (e.g., AP invoice entry vs AP approval)
- Risk: This combination would allow a single user to perform and approve the same transaction, bypassing required controls.

We can proceed only if:

1. The request is adjusted to remove [Conflicting Role], **or**  
2. A documented SoD exception with compensating controls is approved by [Business Owner] and the SAP Security lead.

Please advise how you would like to proceed. We can help identify alternative role options if needed.

Regards,  
[Analyst Name]  
SAP Security Help Desk

---

### 5. Reminder – Pending Approval

**When to use:** An approver has not yet acted on an approval request and SLA timing is at risk.

Hello [Approver Name],

This is a reminder that ticket [Ticket ID] for [User Name] is awaiting your approval. The request covers:

- Role(s): [Role List]
- Requested by: [Requester Name]
- Business justification: [Summary]

To keep this request within SLA, please approve or reject the access in the ticket workflow. If you need additional information before deciding, let me know.

Thank you,  
[Analyst Name]  
SAP Security Help Desk

---

### 6. Access Removal Confirmation

**When to use:** Confirm completion of a role removal or user lock/termination request.

Hello [Requester Name],

We have completed the access removal requested in ticket [Ticket ID] for [User Name]. Details:

- Roles removed / status changed: [Details]
- Effective date/time: [Date / Time]
- Notes: [Any findings, dependencies, or follow-up actions]

Please confirm if any additional cleanup is required (for example, removal from related distribution lists or applications). Access change logs have been updated for audit tracking.

Regards,  
[Analyst Name]  
SAP Security Help Desk

---

### 7. Temporary Firefighter Access Granted

**When to use:** Communicate approval and conditions for emergency firefighter access.

Hello [Requester Name],

Temporary firefighter access has been granted per ticket [Ticket ID]. Summary:

- User / Firefighter ID: [User or FF ID]
- Validity window: [Start Date/Time] to [End Date/Time]
- Approved by: [Business Owner], [SAP Security Lead]
- Scope: [Brief description of tasks allowed]

Please ensure that only the documented emergency activities are performed during this window. SAP Security will review usage logs after the window closes. Access will automatically end at the stated time; contact us if an extension is required and we will initiate a new approval.

Regards,  
[Analyst Name]  
SAP Security Help Desk

---

### 8. Follow-Up – Access Review Attestation

**When to use:** Request manager confirmation during periodic access recertification.

Hello [Manager Name],

As part of the scheduled SAP access review, please review the attached list of users and roles for your area (ticket [Ticket ID]). For each user, confirm whether the current access remains appropriate or indicate any changes required (additions, removals, or role changes).

Please respond by [Due Date] so we can update our records and remediate any exceptions or SoD conflicts. If you need role descriptions or SoD guidance, the SAP Security team is available to assist.

Thank you for supporting our RBAC and SoD controls.

Regards,  
[Analyst Name]  
SAP Security Help Desk
