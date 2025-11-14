# Role-Based Access Control (RBAC) & Segregation of Duties (SoD) Policy – MedCare Supplies Inc.

## Purpose

This policy defines how access to SAP S/4HANA is designed, granted, monitored, and reviewed at MedCare Supplies Inc. It establishes role-based access control (RBAC), segregation of duties (SoD) safeguards, formal approval requirements, and evidence retention practices to support secure operations and audit readiness.

## Scope

- Applies to all SAP S/4HANA production and non-production systems supporting finance, procurement, sales, warehouse, and HR processes.
- Covers all business and IT users who request, receive, approve, or administer SAP access at MedCare Supplies Inc.

## Core Principles

- **Least privilege**  
  Users receive only the minimum access required to perform their defined job duties.

- **Role-based access**  
  Access is granted through approved SAP business and IT roles. Direct authorization assignment is prohibited except as part of a documented emergency or remediation effort.

- **Segregation of duties**  
  Roles are designed to prevent a single user from controlling conflicting steps in key business processes (e.g., initiation and approval of high-risk transactions).

- **Controlled emergency access**  
  Firefighter (break-glass) access is restricted to genuine emergencies, time-bound, and continuously monitored.

- **Formal approvals**  
  All access grants, changes, and removals require documented approval from designated approvers (business owners and SAP Security/IT).

- **Regular reviews**  
  Critical roles and user assignments are reviewed on a scheduled cadence to confirm ongoing business need and identify SoD issues.

- **Auditability**  
  Ticket records, access change logs, SoD reports, and exception registers are retained as formal evidence for internal and external audits.

## RBAC Model Overview

- SAP roles are defined and cataloged (e.g., in `data/roles.csv`) and grouped by functional area, such as:
  - Accounts Payable (e.g., `Z_FI_AP_CLERK`, `Z_FI_AP_MANAGER`)
  - Accounts Receivable (e.g., `Z_FI_AR_CLERK`, `Z_FI_AR_MANAGER`)
  - Procurement and materials management (e.g., `Z_MM_BUYER`, `Z_MM_GR_CLERK`)
  - Sales and customer service (e.g., `Z_SD_ORDER_ENTRY`, `Z_SD_MANAGER`)
  - Warehouse and logistics roles
  - HR administration and payroll (e.g., `Z_HR_ADMIN`, `Z_HR_PAYROLL`)
  - IT administration roles for Basis and Security (e.g., `Z_BASIS_ADMIN`, `Z_SEC_ADMIN`)

- Each role encapsulates a defined set of SAP transactions, authorizations, and business tasks. Role design explicitly aims to avoid embedding conflicting duties.

- Business users are typically assigned one to three roles aligned to their department and job function. Manager roles, IT administrator roles, and firefighter roles are classified as **critical** and require enhanced approval, monitoring, and review.

## Segregation of Duties (SoD) Rules

SoD controls reduce the risk of fraud, error, and unauthorized activity by preventing a single user from executing incompatible activities in end-to-end processes. Key SoD domains include, but are not limited to:

- **AP entry vs AP approval**  
  Users who enter vendor invoices (e.g., `Z_FI_AP_CLERK`) must not approve or execute vendor payments (e.g., `Z_FI_AP_MANAGER`).  
  **Risk:** Unauthorized or fraudulent payments.

- **AR entry vs AR approval**  
  Users who post receivables must not approve credit memos or write-offs.  
  **Risk:** Misstatement of revenue or concealment of bad debt.

- **Basis administration vs Security administration**  
  Technical administration (`Z_BASIS_ADMIN`) is separated from role and security configuration (`Z_SEC_ADMIN`).  
  **Risk:** Unrestricted, unmonitored control over application and security configuration.

- **HR master data vs payroll execution**  
  HR administrators maintaining employee records (`Z_HR_ADMIN`) must not run payroll or process payroll disbursements (`Z_HR_PAYROLL`).  
  **Risk:** Creation of fictitious employees or manipulation of pay.

- **Business roles vs firefighter access**  
  Users with firefighter roles (`Z_FIRE_FIGHTER`) must not retain conflicting business roles that would allow uncontrolled, high-risk activity during emergency sessions.  
  **Risk:** Bypassed controls under the guise of emergency work.

Concrete SoD rule combinations are maintained (e.g., in `data/sod_rules.csv`). Incompatible capabilities must reside with different individuals unless a documented, time-bound exception is approved with compensating controls.

## Role Assignment & Approval Rules

- **Who can request access**  
  Hiring managers, department managers, or designated access coordinators submit SAP access requests via the approved ticketing system.

- **Business role approvals**  
  Business role assignments require approval from the user’s manager or designated business owner. For cross-functional access, additional approvals may be required from each relevant process owner.

- **IT and critical role approvals**  
  Assignments for IT admin, security admin, and other critical roles must be approved by the SAP Security lead or designated IT manager. Firefighter access requires dual approval from both the functional owner and SAP Security lead.

- **SoD compliance checks**  
  Proposed role combinations are validated against SoD rules prior to provisioning. Users must not be assigned conflicting roles unless an exception is documented and approved by the business owner and SAP Security lead, including defined compensating controls.

- **Role removal**  
  Role removals initiated by transfers, terminations, reviews, or audit findings must be confirmed by the relevant business owner or compliance lead and recorded in the ticketing system or access change log.

## Firefighter Access Governance

- Firefighter access is authorized only for:
  - Break-glass incidents (e.g., production outages),
  - Critical production issues impacting business continuity, or
  - Urgent regulatory or audit deadlines when standard access is insufficient.

- Eligible users:
  - Must be trained on firefighter procedures and responsibilities.
  - Must be explicitly approved by both the functional owner and SAP Security lead.

- Access characteristics:
  - Granted for the minimum necessary scope and duration, typically measured in hours, not days.
  - Validity periods are enforced in SAP (e.g., start/end date or time-restricted roles).

- Operational requirements:
  - Each firefighter assignment must be tied to a specific ticket capturing business justification, time window, and approvals.
  - Firefighter activity logs are reviewed by the SAP Security team after use; key actions are summarized and sent to the business owner for attestation.
  - Firefighter roles are removed or disabled immediately after the approved window unless an extension is re-approved and logged.

## Access Reviews and Recertifications

- **Business role reviews**  
  Department managers perform periodic (e.g., quarterly) reviews of user access to confirm ongoing business need and alignment with job responsibilities.

- **Critical role and firefighter reviews**  
  Critical IT roles, manager roles, and firefighter assignments are reviewed on a more frequent cadence (monthly or quarterly depending on risk) to ensure they remain justified and properly used.

- **SoD reviews**  
  SoD conflict reports are generated for each review cycle and provided to business owners and compliance. Identified conflicts must be:
  - Remediated (e.g., by reassigning roles), or  
  - Documented as formal, time-bound exceptions with compensating controls.

- **Evidence capture**  
  Review results, approvals, and remediation actions are recorded in the ticketing system or in dedicated review logs and retained as audit evidence.

## Exceptions and Violations

- **Exceptions**  
  When a SoD conflict or policy deviation is justified by business need, an exception must be documented and approved before access is granted or retained. Each exception record must include:
  - Description of the risk and conflicting roles,
  - Business justification,
  - Start and end date,
  - Compensating controls, and
  - Approvals from the business owner and SAP Security lead.  

  Exceptions are tracked and revalidated prior to expiration.

- **Violations**  
  Unapproved access, SoD breaches, or non-compliance with this policy are treated as violations. Violations trigger:
  - Immediate remediation (removal or adjustment of access),
  - Notification to the SAP Security lead and, where appropriate, Compliance or Internal Audit,
  - Investigation of root cause and process improvements, and
  - Potential disciplinary action in line with corporate policy for repeated or severe cases.

## Audit Evidence

- Audit evidence for SAP access control includes, at minimum:
  - Ticket histories and approval records,
  - Access change logs (e.g., `data/access_changes.csv` and derived reports),
  - SoD conflict and exception reports,
  - Periodic access review and recertification records, and
  - Firefighter usage logs and attestations.

- The SAP Security team retains these records in accordance with corporate retention requirements to support internal audits, external audits, and regulatory examinations, and to demonstrate effective operation of RBAC and SoD controls in SAP S/4HANA.
