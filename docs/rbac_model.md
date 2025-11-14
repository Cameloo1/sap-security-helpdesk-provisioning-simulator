# SAP S/4HANA RBAC Model – MedCare Supplies Inc.

This document defines the role-based access control (RBAC) model used in the SAP Security Help Desk & Provisioning Simulator for MedCare Supplies Inc., a nationwide distributor of medical supplies. The RBAC design mirrors how the company’s SAP S/4HANA security function structures access for business and IT users while keeping the scope intentionally streamlined for training and demonstration purposes.

The model focuses on realistic job-aligned roles, separation of duties (SoD) awareness, and controls that an entry-level SAP Security Analyst is expected to manage. It is written as an internal security design note to support provisioning, ticket handling, and audit evidence within the simulator.

## SAP Modules and Business Areas
- FI (Financial Accounting): Accounts Payable, Accounts Receivable, General Ledger
- MM (Materials Management): Procurement and supplier collaboration
- SD (Sales and Distribution): Sales order processing and customer billing
- WM (Warehouse Management): Inventory handling and outbound logistics
- HR (Human Resources): Employee master data and payroll processing
- Basis / Security: Technical administration, batch jobs, and security operations

## Role Catalog

| Business Task | Role ID | Role Name | Module | Example T-codes | Description |
| --- | --- | --- | --- | --- | --- |
| Enter vendor invoices | R_AP_CLERK | Z_FI_AP_CLERK | FI | FB60, FB65 | Posts vendor invoices and credits; no payment authorization. |
| Approve AP payments | R_AP_MANAGER | Z_FI_AP_MANAGER | FI | F110, F-53 | Reviews payment proposals, releases payments, handles escalations. |
| Enter customer invoices | R_AR_CLERK | Z_FI_AR_CLERK | FI | FB70, FB75 | Creates customer billing documents and credit memos. |
| Manage AR receipts/write-offs | R_AR_MANAGER | Z_FI_AR_MANAGER | FI | F-28, F-32 | Applies incoming cash, approves write-offs, manages disputes. |
| Raise purchase requisitions and POs | R_MM_BUYER | Z_MM_BUYER | MM | ME21N, ME22N | Creates and maintains purchase orders with assigned vendors. |
| Record goods receipt & invoice verification | R_MM_GR_CLERK | Z_MM_GR_CLERK | MM | MIGO, MIR7 | Confirms deliveries, posts goods receipts, assists with invoice checks. |
| Enter sales orders | R_SD_CLERK | Z_SD_ORDER_ENTRY | SD | VA01, VA02 | Captures and modifies customer sales orders within assigned regions. |
| Approve pricing/discounts | R_SD_MANAGER | Z_SD_MANAGER | SD | VK11, V_KONH | Approves discounts, maintains condition records, manages escalations. |
| Execute warehouse picks/putaways | R_WM_CLERK | Z_WM_CLERK | WM | LT01, LT10 | Manages transfer orders for inbound/outbound warehouse activities. |
| Maintain HR master data | R_HR_ADMIN | Z_HR_ADMIN | HR | PA30, PA40 | Processes hires, transfers, terminations, and position updates. |
| Process HR payroll | R_HR_PAYROLL | Z_HR_PAYROLL | HR | PC00_M99_CALC | Runs payroll simulation and execution activities. |
| Maintain GL & closing entries | R_GL_ACCOUNTANT | Z_FI_GL_ACCOUNT | FI | F-02, FB50 | Posts general ledger journals and supports period close. |
| Basis system administration | R_BASIS_ADMIN | Z_BASIS_ADMIN | Basis | SU01, SM37 | Maintains technical settings, batch jobs, and system monitoring. |
| Security configuration | R_SEC_ADMIN | Z_SEC_ADMIN | Basis | PFCG, SUIM | Designs roles, analyzes authorizations, manages security audit logs. |
| Emergency support access | R_FIREFIGHTER | Z_FIRE_FIGHTER | Cross | SE16N, SE38 | Time-bound firefighter access for break/fix with logging enforced. |

## Role Criticality and Risk
Roles are categorized to guide approvals, monitoring, and audit coverage:
- Low: View-only or informational access (not represented in this focused catalog).
- Medium: Operational support duties with limited financial impact (e.g., warehouse tasks).
- High: Transactional roles that post or change financial/operational data (clerical roles).
- Critical: Roles that authorize payments, approve discounts, perform system administration, or grant broad emergency access.

| Criticality | Roles |
| --- | --- |
| Medium | Z_WM_CLERK |
| High | Z_FI_AP_CLERK, Z_FI_AR_CLERK, Z_MM_BUYER, Z_MM_GR_CLERK, Z_SD_ORDER_ENTRY, Z_HR_ADMIN, Z_FI_GL_ACCOUNT |
| Critical | Z_FI_AP_MANAGER, Z_FI_AR_MANAGER, Z_SD_MANAGER, Z_HR_PAYROLL, Z_BASIS_ADMIN, Z_SEC_ADMIN, Z_FIRE_FIGHTER |

## RBAC Policy Rules
- Business users must not hold technical administrator roles (`Z_BASIS_ADMIN`, `Z_SEC_ADMIN`); only IT personnel with specific approval may receive them.
- `Z_FI_AP_CLERK` and `Z_FI_AP_MANAGER` must not be combined on a single user without an approved SoD exception ticket and compensating controls.
- `Z_FI_AR_CLERK` and `Z_FI_AR_MANAGER` require the same separation of duties safeguards.
- Firefighter role `Z_FIRE_FIGHTER` may only be provisioned to authorized IT support users for limited duration with an incident or change ticket, management approval, and log review.
- Users should hold no more than three business roles aligned to their job description; cross-functional access requires manager approval and risk review.
- HR-sensitive combinations such as `Z_HR_ADMIN` and `Z_HR_PAYROLL` must undergo SoD review and are limited to senior HR personnel with signed approvals.
- All access changes must originate from a tracked ticket, include business owner approval, and be evaluated against SoD rules prior to provisioning.
- Terminations trigger immediate removal of all roles and lockout of user accounts within SLA timeframes.

## Integration with SoD Rules
The RBAC structure aligns with `data/sod_rules.csv`, which enumerates incompatible role pairings. These rules flag combinations such as `Z_FI_AP_CLERK` + `Z_FI_AP_MANAGER`, `Z_BASIS_ADMIN` + `Z_SEC_ADMIN`, and any business-critical role combined with `Z_FIRE_FIGHTER`. During provisioning, analysts compare requested assignments against the SoD dataset to maintain clean user profiles and document exceptions where business necessity dictates.

## How This RBAC Model Supports the Simulator
- `data/roles.csv` mirrors the role catalog above, providing IDs, names, module tags, and criticality levels for downstream analysis.
- `data/user_role_assignments.csv` uses these roles to illustrate typical user access (clean assignments) and deliberate SoD conflicts for training scenarios.
- `data/tickets.csv` references the same role IDs for new hire, role add, transfer, and termination requests processed by the simulated security help desk.
- Audit-ready reports generated by the simulator focus on critical roles, SoD-sensitive combinations, and users with firefighter access, demonstrating how the RBAC model underpins compliance metrics and review activities.

