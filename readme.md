<<<<<<< HEAD
# SAP Security Help Desk & Provisioning Simulator - WIP
=======
# SAP Security Help Desk & Provisioning Simulator (S/4HANA)
>>>>>>> 5d66d4a (Finalize SAP security helpdesk updates)

A simulated SAP Security help desk for user provisioning, role-based access control (RBAC), segregation of duties (SoD) checks, metrics, and audit evidence in a S/4HANA-style environment.

## Scenario

MedCare Supplies Inc. operates SAP S/4HANA to run finance, supply chain, HR, and supporting IT operations. This simulator models the SAP Security team that processes access tickets for new hires, transfers, role changes, lock/unlock events, and emergency firefighter access. Synthetic datasets and documentation capture how the team collaborates with business owners, IT, and auditors to protect sensitive processes.

[Full scenario](docs/scenario.md)

---

## Architecture & Data Model

The project is intentionally lightweight and file-driven:

- `data/` holds structured CSV datasets that act as the “system of record”.
- `src/` contains Python analytics and reporting scripts.
- `docs/` consolidates SOPs, runbooks, policies, and audit notes, with supporting images under `docs/img/`.

### Data Files

- `data/users.csv` – SAP user directory with department, status, and lifecycle dates.
- `data/roles.csv` – Business-aligned SAP roles with module tags and criticality.
- `data/user_role_assignments.csv` – Snapshot of business and firefighter access by user.
- `data/tickets.csv` – SAP Security help desk queue covering all ticket types.
- `data/access_changes.csv` – Log of provisioning and de-provisioning actions tied to tickets.
- `data/sod_rules.csv` – Segregation-of-duties rules that define incompatible role combinations.

#### users.csv schema

| Column       | Description                                                                 |
| ------------ | --------------------------------------------------------------------------- |
| `user_id`    | Unique MedCare user identifier used across datasets.                        |
| `full_name`  | Display name used in reports and audit evidence.                            |
| `department` | Functional area (AP, AR, Procurement, Sales, Warehouse, HR, IT, etc.).      |
| `status`     | Current access state (for example `Active`, `Inactive`, `Locked`).          |
| `start_date` | Hire date captured for joiner workflows.                                    |
| `end_date`   | Termination date when applicable.                                           |

#### tickets.csv schema

| Column         | Description                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------------- |
| `ticket_id`    | Unique help desk request ID (e.g. `T0001`).                                                       |
| `request_type` | Workflow category (e.g. `New Hire`, `Role Add`, `Transfer`, `Lock User`, `Firefighter Request`). |
| `module`       | SAP functional area impacted (FI, MM, SD, HR, Basis, etc.).                                       |
| `user_id`      | Target user, linked to `users.csv`.                                                               |
| `priority`     | SLA driver (for example `Low`, `Medium`, `High`).                                                |
| `status`       | Ticket lifecycle state (e.g. `New`, `In Progress`, `Pending Approval`, `Closed`).                |
| `created_at`   | Timestamp when the ticket was opened.                                                             |
| `resolved_at`  | Timestamp when work was completed.                                                                |
| `sla_breached` | SLA performance indicator (`Yes` / `No`).                                                         |
| `reopened`     | Whether the ticket was reopened after initial resolution (`Yes` / `No`).                          |
| `approval_status` | Business/security approval outcome (e.g. `Approved`, `Rejected`, `Pending`).                  |
| `sod_flagged`  | Whether SoD review identified a conflict for this request (`Yes` / `No`).                         |

Example visualizations:

![Users sample](docs/img/users_sample.png)

![Tickets sample](docs/img/tickets_sample.png)

---

## RBAC & SoD Model

RBAC and SoD are modeled explicitly in `data/roles.csv`, `data/user_role_assignments.csv`, and `data/sod_rules.csv`:

- Business roles align with FI (AP, AR, GL), MM, SD, WM, HR, and Basis/Security functions.
- Critical access (AP/AR manager roles, HR payroll, Basis/Security admins, Firefighter) is tagged with higher criticality to drive escalated approval and monitoring.
- Firefighter access is treated as time-bound emergency support with dedicated request types and approvals.
- SoD rules capture incompatible pairings such as:
  - AP invoice entry vs. AP payment release.
  - AR billing vs. AR cash application.
  - Basis admin vs. Security admin.
  - Business roles combined with firefighter roles.
- These rules are used to flag risky ticket outcomes and feed SoD-centric reporting.

![RBAC Model](docs/img/rbac_model.png)

[RBAC details](docs/rbac_model.md)

---

## Ticket Lifecycle & Workflows

Tickets follow a simple ITSM-style lifecycle:

- `New` → `In Progress` → `Pending Approval` → `Pending Info` → `Resolved` → `Closed`.

SAP Security analysts own triage and provisioning activities, business managers supply approvals and clarifications, and Basis/Security admins handle elevated or firefighter access.

![Ticket lifecycle](docs/img/ticket_lifecycle.png)

[Ticket lifecycle](docs/ticket_lifecycle.md)  
[Provisioning runbook](docs/provisioning_runbook.md)  
[Helpdesk SOP](docs/helpdesk_sop.md)

Provisioning workflows cover:

- Joiner–Mover–Leaver events (new hires, transfers, terminations).
- Role add/remove requests.
- Lock/unlock actions.
- Emergency firefighter access.

Each change is conceptually checked against SoD rules, routed for the correct business/security approvals, and recorded in `data/access_changes.csv` to support downstream analytics and audits.

---

## Analytics & KPIs

The `/src` folder contains small analytics scripts that simulate operational reporting for a SAP Security team:

- `src/ticket_metrics.py`  
  Calculates ticket volume, SLA compliance, resolution hours, reopen rates, and trends by request type and priority, writing a markdown summary to `reports/ticket_metrics_summary.md`.

- `src/access_change_reports.py`  
  Summarizes access changes by role, department, and criticality, producing `reports/access_change_summary.md` and highlighting changes to highly privileged roles.

- `src/ticket_sod_checker.py`  
  Evaluates SoD conflicts across provisioning-related tickets using `data/sod_rules.csv`, flags impacted requests, and outputs `reports/sod_ticket_summary.md` plus an updated ticket extract with SoD indicators.

### Running the analytics

```bash
python -m venv .venv
source .venv/bin/activate  # use .\.venv\Scripts\activate on Windows
pip install -r requirements.txt

python src/ticket_metrics.py
python src/access_change_reports.py
python src/ticket_sod_checker.py
````

Example outputs:

![Ticket metrics summary](docs/img/ticket_metrics_summary.png)

![Access change summary](docs/img/access_change_summary.png)

![SoD ticket summary](docs/img/sod_ticket_summary.png)

Key KPIs demonstrate:

* SLA performance in a fast-paced help desk.
* Volume and distribution of critical role changes.
* Frequency and handling of SoD-flagged tickets across new hires, transfers, and role adjustments.

An optional notebook, `notebooks/ticket_metrics_walkthrough.ipynb`, can be used for an interactive demonstration of the same data and metrics.

---

## Audit Evidence

The simulator is structured to produce an “audit evidence pack” from its datasets and reports:

* Critical role assignments and changes over a period.
* Termination lockouts and follow-up de-provisioning.
* Firefighter requests, approvals, and assignments.
* SoD-flagged requests and any (simulated) exceptions.

`docs/audit_evidence_pack.md` describes how to answer common audit inquiries (e.g. “show all critical role changes this quarter,” “prove that terminated users are locked and roles removed”) using the markdown reports under `/reports` and filtered CSV extracts under `/data`.

[Audit evidence pack](docs/audit_evidence_pack.md)

![Termination report sample](docs/img/termination_report_sample.png)

---

## Mapping to SAP Security Analyst Responsibilities

This simulator is designed to align with typical SAP Security Analyst duties:

* **Handling day-to-day SAP Security help desk tickets**
  Modeled via `data/tickets.csv`, the lifecycle in `docs/ticket_lifecycle.md`, and operational guidance in `docs/helpdesk_sop.md`.

* **Understanding RBAC and SoD controls**
  Demonstrated through `data/roles.csv`, `data/user_role_assignments.csv`, `data/sod_rules.csv`, and the design documented in `docs/rbac_model.md`.

* **Provisioning SAP user accounts (set up new, change, and remove)**
  Captured in `docs/provisioning_runbook.md` and reflected in `data/access_changes.csv` as a history of access changes tied to tickets.

* **Communicating with IT and business stakeholders about security issues**
  Represented by `docs/communication_templates.md` and the documented approval workflows in the lifecycle and runbook.

* **Coordinating collection and preparation of security data for auditors**
  Implemented by the analytics scripts in `/src` and aggregation guidance in `docs/audit_evidence_pack.md`.

* **Developing documentation such as work instructions, policies, and procedures**
  Centralized in `docs/helpdesk_sop.md`, `docs/rbac_policy_summary.md`, `docs/provisioning_runbook.md`, and `docs/ticket_lifecycle.md`.

---

## Future Extensions

Potential next steps to evolve this simulator into a more complete platform:

* Build a FastAPI + HTMX web UI to browse tickets, approvals, SoD flags, and metrics.
* Replace CSV storage with a relational database such as PostgreSQL for multi-user simulations and richer queries.
* Integrate with ITSM APIs (ServiceNow, Jira) to ingest real tickets or push simulated results.
* Expand SoD rule libraries and align them with SAP GRC-style workflows and compensating control tracking.
* Add automated test data generators to simulate different volumes, SLA patterns, and incident scenarios.

