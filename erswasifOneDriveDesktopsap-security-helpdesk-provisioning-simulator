# SAP Security Help Desk & Provisioning Simulator - WIP

MedCare Supplies Inc. uses this simulator to model SAP S/4HANA security operations end to end: user provisioning, help desk ticketing, segregation-of-duties (SoD) analysis, and audit storytelling. The dataset underpins training labs and analytical scripts in `src/` that compute metrics, generate audit packs, and flag risky access combinations.

## Data Model

The simulator’s core CSV datasets live in `data/`. Each table is intentionally small but realistic, enabling analysts to correlate tickets, provisioning activity, and SoD risk indicators.

### Users (`data/users.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `user_id` | String (U####) | Unique MedCare employee identifier used across all datasets. |
| `full_name` | String | Person’s name for reporting and audit evidence. |
| `department` | Enum | Business function (AP, AR, Procurement, Sales, Warehouse, HR, IT). |
| `status` | Enum | Employment state (`Active`, `Inactive`). |
| `start_date` | Date (YYYY-MM-DD) | Hire or start date in SAP. |
| `end_date` | Date (YYYY-MM-DD or empty) | Exit date when terminated or transferred out. |

![Sample users dataset](docs/img/users_sample.png)

### Roles (`data/roles.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `role_id` | String | Provisioning key (e.g., `R_AP_CLERK`). |
| `role_name` | String | SAP technical role name (Z-codes). |
| `module` | Enum | SAP module focus (FI, MM, SD, WM, HR, Basis). |
| `description` | String | Business summary for the role. |
| `criticality` | Enum | Risk rating (`Medium`, `High`, `Critical`) used for approvals and audit scope. |

![RBAC catalog](docs/img/rbac_model.png)

### User Role Assignments (`data/user_role_assignments.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `user_id` | String | Links to `users.csv`. |
| `role_id` | String | Links to `roles.csv`. |
| `assignment_type` | Enum | `Standard` or `Firefighter`, supporting SoD analysis. |
| `assignment_start` | Date | Effective date for the role. |
| `assignment_end` | Date (optional) | Removal date when assignment ended. |

### Tickets (`data/tickets.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `ticket_id` | String (T####) | Unique help desk request ID. |
| `request_type` | Enum | Workflow (`New Hire`, `Role Add`, `Role Remove`, `Transfer`, `Lock User`, `Unlock User`, `Firefighter Request`). |
| `module` | Enum | Functional area impacted (FI, MM, SD, HR, Basis, All). |
| `user_id` | String | Target user for the request. |
| `priority` | Enum | SLA driver (`Low`, `Medium`, `High`). |
| `status` | Enum | Ticket lifecycle state. |
| `created_at` | Date | Request opened date. |
| `resolved_at` | Date (optional) | Completion date when work finished. |
| `requester` | String | Business approver/submitter handle. |
| `short_description` | String | Human-readable summary of the change. |
| `sla_breached` | Yes/No | SLA performance indicator. |
| `reopened` | Yes/No | Whether the ticket was reworked. |
| `approval_status` | Enum | Approval outcome (`Approved`, `Pending`, `Rejected`). |
| `sod_flagged` | Yes/No | Indicates SoD conflict detected during review. |

![Sample tickets dataset](docs/img/tickets_sample.png)

## Ticket Lifecycle

- **New** – Ticket is logged and awaits SAP Security triage.
- **In Progress** – Analyst is actively evaluating and executing the request.
- **Pending Approval** – Awaiting business or security authorization before work can continue.
- **Pending Info** – Waiting on additional details or documentation from the requester.
- **Resolved** – SAP changes are complete; confirmation from the requester is pending.
- **Closed** – Ticket is confirmed complete or auto-closed after the confirmation window.

Refer to `docs/ticket_lifecycle.md` for detailed state definitions and workflow guidance. *(Embed lifecycle diagram here when available.)*

## Provisioning Workflows

- Review the step-by-step runbook for SAP user provisioning and access changes in `docs/provisioning_runbook.md`.

### Access Changes (`data/access_changes.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `change_id` | String (C####) | Unique provisioning action ID. |
| `ticket_id` | String | References the driving help desk ticket. |
| `user_id` | String | Target user receiving the change. |
| `change_type` | Enum | `AddRole`, `RemoveRole`, or `StatusChange`. |
| `role_id` | String (optional) | Role impacted for add/remove actions. Empty for status updates. |
| `old_value` | String | Previous state (`NotAssigned`, `Assigned`, or prior status). |
| `new_value` | String | Resulting state (`Assigned`, `Removed`, or new status). |
| `changed_at` | Date | Execution date tied to SLA calculations. |

### Segregation of Duties Rules (`data/sod_rules.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `rule_id` | String | Identifier for the SoD control. |
| `conflict_name` | String | Human-friendly conflict description. |
| `role_set_1` | String | First role (or wildcard) in the conflicting pair. |
| `role_set_2` | String | Second role in the conflict. |
| `risk_level` | Enum | Severity (`Medium`, `High`, `Critical`). |
| `description` | String | Rationale used in SoD reporting. |

These schemas power the simulator’s analytics, ensuring every ticket is traceable to user role changes and SoD outcomes for audit narratives.

