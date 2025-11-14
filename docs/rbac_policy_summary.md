# Role-Based Access Control (RBAC) & Segregation of Duties Policy – MedCare Supplies Inc.

## Purpose

This policy defines how SAP S/4HANA access is governed at MedCare Supplies Inc. through role-based access control, segregation-of-duties (SoD) safeguards, formal approvals, and evidence retention to support compliance and audit readiness.

## Scope

- Applies to SAP S/4HANA production and non-production systems supporting finance, procurement, sales, warehouse, and HR processes.
- Covers all business and IT users who request, receive, or administer SAP access across MedCare Supplies Inc.

## Core Principles

- **Least privilege**: Users are granted only the access required to perform their assigned duties.
- **Role-based access**: Access is delivered through approved SAP business and IT roles; direct authorization assignment is prohibited unless part of an approved emergency fix.
- **Segregation of duties**: Roles are designed to separate incompatible tasks across finance, supply chain, and HR processes.
- **Controlled emergency access**: Firefighter access is limited to break-glass emergencies, time-bound, and monitored.
- **Formal approvals**: All access grants, changes, and removals require documented approval from authorized approvers.
- **Regular reviews**: Critical roles and user assignments are reviewed on a defined cadence to confirm ongoing business need.
- **Auditability**: Ticket records, access change logs, and SoD reports serve as evidence for internal and external audits.

## RBAC Model Overview

- SAP roles are cataloged in `data/roles.csv` and grouped by functional area:
  - Accounts Payable (e.g., `Z_FI_AP_CLERK`, `Z_FI_AP_MANAGER`)
  - Accounts Receivable (e.g., `Z_FI_AR_CLERK`, `Z_FI_AR_MANAGER`)
  - Procurement and materials (e.g., `Z_MM_BUYER`, `Z_MM_GR_CLERK`)
  - Sales and customer service (e.g., `Z_SD_ORDER_ENTRY`, `Z_SD_MANAGER`)
  - Warehouse and logistics roles
  - HR administration and payroll (e.g., `Z_HR_ADMIN`, `Z_HR_PAYROLL`)
  - IT roles for Basis and Security administration (`Z_BASIS_ADMIN`, `Z_SEC_ADMIN`)
- Each role encapsulates a defined set of SAP transactions, authorizations, and business tasks. Roles are designed to avoid conflicting duties.
- Business users are typically assigned one to three roles aligned to their department. Manager, IT admin, and firefighter roles are classified as critical and require heightened approval and monitoring.

## Segregation of Duties (SoD) Rules

SoD controls prevent a single user from executing conflicting activities within end-to-end business processes. Key SoD areas include:

- **AP entry vs AP approval**: Users entering invoices (`Z_FI_AP_CLERK`) cannot approve or release payments (`Z_FI_AP_MANAGER`). Risk: unauthorized payments.
- **AR entry vs AR approval**: Users posting receivables cannot approve credit memos or write-offs. Risk: misstatement of revenue.
- **Basis administration vs Security administration**: Technical administration (`Z_BASIS_ADMIN`) is separate from role maintenance (`Z_SEC_ADMIN`). Risk: unrestricted system control.
- **HR master data vs payroll execution**: HR admins maintaining employee records cannot process payroll disbursements (`Z_HR_PAYROLL`). Risk: fraudulent payroll entries.
- **Business roles vs firefighter access**: Users with firefighter roles (`Z_FIRE_FIGHTER`) cannot retain conflicting business roles during emergency access periods. Risk: bypassed controls during emergencies.

Conflicting combinations are detailed in `data/sod_rules.csv`. These capabilities must be held by different individuals unless a documented exception is approved with compensating controls.

## Role Assignment & Approval Rules

- **Who can request**: Hiring managers, department managers, or designated access coordinators submit requests via the ticketing system.
- **Business role approvals**: The requester’s manager (or delegate) must approve business role assignments.
- **IT and critical role approvals**: SAP Security lead or designated IT manager approves assignments for IT admin, security admin, and other critical roles. Dual approval is required for firefighter access.
- **SoD compliance**: Role combinations are validated against SoD rules. No user may hold conflicting roles unless an exception is documented and approved by the business owner and SAP Security lead with compensating controls.
- **Role removal**: Role removals require confirmation from the business owner or compliance lead when prompted by reviews or audit findings.

## Firefighter Access Governance

- Firefighter access is authorized only for break-glass incidents, critical production issues, or urgent regulatory deadlines when standard access is insufficient.
- Eligible recipients must be trained on firefighter procedures and approved by both the functional owner and SAP Security lead.
- Access is granted for the minimum necessary duration, typically hours rather than days. Validity windows are enforced in SAP.
- Each firefighter assignment must reference a ticket capturing justification, approvals, and scope. Post-usage logs are reviewed by the SAP Security team and forwarded to the business owner for attestation.
- Firefighter IDs and roles are disabled immediately after the approved window unless an extension is reapproved.

## Access Reviews and Recertifications

- Business role assignments are reviewed quarterly by department managers to confirm ongoing need.
- Critical IT roles, manager roles, and firefighter assignments undergo monthly or quarterly attestations depending on risk.
- SoD conflict reports are generated and distributed to business owners during each review cycle. Identified conflicts must be remediated promptly or documented as time-bound exceptions.
- Review results, approvals, and remediation actions are recorded in the ticketing system or dedicated review logs for audit evidence.

## Exceptions and Violations

- **Exceptions**: Must document the risk, justification, start and end date, compensating controls, and approvals from both the business owner and SAP Security lead. Exceptions are tracked and revalidated before expiration.
- **Violations**: Unapproved access or SoD breaches trigger immediate remediation, notification to the SAP Security lead, and escalation to Compliance. Recurrent violations may lead to disciplinary action per corporate policy.

## Audit Evidence

- Ticket histories, approval records, `data/access_changes.csv`, SoD exception logs, and analytics generated by the simulator (e.g., SoD summaries, access change reports) provide the official evidence trail for audits.
- The SAP Security team retains these records in accordance with corporate retention policies to support internal, external, and regulatory audit requirements.

