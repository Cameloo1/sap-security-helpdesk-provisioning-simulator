# Scenario: MedCare Supplies Inc.

## Business Overview

MedCare Supplies Inc. is a mid-sized distributor of medical equipment, consumables, and patient-care products serving hospitals, clinics, and integrated health networks across the United States. The company runs its core operations on SAP S/4HANA, covering order intake, supplier management, fulfillment, invoicing, and financial close.

Because MedCare operates in healthcare, SAP security is expected to:
- Protect sensitive customer and financial data.
- Keep supply-chain operations stable.
- Produce clean, repeatable evidence for audits and regulatory reviews.

This simulator focuses on how the SAP Security team supports those goals through day-to-day operations, not on SAP configuration or customizing.

---

## SAP S/4HANA Landscape

MedCare operates a single SAP S/4HANA production environment with QA and development systems behind it. For this project, the relevant functional scope is:

- **FI (Finance)**  
  - Accounts Payable (AP)  
  - Accounts Receivable (AR)  
  - General Ledger (GL)
- **MM (Materials Management)**  
  - Procurement and inventory-related processes
- **SD (Sales and Distribution)**  
  - Order management, delivery, and billing
- **HCM / HR**  
  - Employee master data and basic lifecycle events
- **Basis & Security**  
  - System administration, user and role management, and technical support

The simulator models how security is applied across these modules via roles, approvals, and ticket-driven changes.

---

## Business Processes in Scope

The project concentrates on three core process areas and their security implications:

### Procure-to-Pay (P2P)

Covers vendor setup, purchase requisitions, purchase orders, goods receipt, invoice verification, and vendor payments. Typical actors:

- Procurement analysts (create and manage POs)
- Warehouse personnel (confirm goods receipt)
- AP clerks and AP managers (post invoices and execute payments)

Security focus:
- Keep requesting, approving, and paying duties separated.
- Ensure AP staff cannot independently control the full payment cycle.

### Order-to-Cash (O2C)

Covers sales orders, deliveries, billing, and cash application. Typical actors:

- Sales coordinators (enter orders)
- Warehouse staff (pick and ship)
- Billing / AR staff (invoice and apply cash)

Security focus:
- Prevent a single user from creating orders, manipulating pricing, and posting cash adjustments without oversight.

### HR Master Data

HR manages new hires, transfers, and terminations that feed SAP identity records.

Security focus:
- Drive joiner–mover–leaver (JML) workflows.
- Ensure new access is appropriate, transfers are reflected promptly, and terminated users are locked and cleaned up on time.

Across all processes, SAP roles map to specific transactions, Fiori apps, and responsibilities. The SAP Security team verifies that requested access aligns to these duties and that high-risk combinations are controlled.

### Data Model Snapshot

The README’s **Data Model** section documents every CSV schema (users, roles, user-role assignments, tickets, access changes, and SoD rules) along with screenshots for quick orientation. Those datasets power the scenarios below, letting you trace each ticket to the actual provisioning actions and SoD outcomes it triggered.

---

## SAP Security Team Responsibilities

Within this scenario, the SAP Security team is responsible for:

- **Ticket handling**  
  Processing daily SAP security tickets for:
  - New hires, transfers, and terminations  
  - Role additions/removals  
  - Lock/unlock requests  
  - Firefighter / emergency access

- **RBAC and basic SoD enforcement**  
  Applying role-based access control and checking simple, high-impact conflicts, such as:
  - AP invoice posting vs. AP payment release  
  - AR invoice posting vs. AR write-offs  
  - Basis admin vs. Security admin  
  - Business roles vs. firefighter access

- **Business and IT coordination**  
  Working with:
  - Business process owners for access approvals and clarifications  
  - IT/Basis teams for technical issues and escalations

- **User lifecycle operations**  
  Locking, unlocking, and updating accounts based on:
  - HR notifications  
  - JML procedures  
  - Policy-driven reviews

- **Documentation and standardization**  
  Maintaining:
  - Provisioning runbooks and checklists  
  - Help desk SOPs  
  - RBAC and SoD guidelines

- **Audit support**  
  Producing:
  - Access-change history and critical-role reports  
  - Termination handling evidence  
  - Ticket-level approval history and comments  

---

## Simulator Scope

The **SAP Security Help Desk & Provisioning Simulator** models the main operational artifacts that a SAP Security Analyst at MedCare Supplies would work with:

- **Ticket queue (CSV)**  
  A structured set of SAP security tickets representing:
  - New user creation  
  - Role changes  
  - Lock/unlock and terminations  
  - Firefighter access requests

- **User and role catalog (RBAC)**  
  Data files that define:
  - Users by department and status  
  - Roles by module, description, and criticality  
  - User–role assignments across business and IT functions

- **Lifecycle events**  
  Synthetic examples of:
  - Onboarding, transfers, and offboarding  
  - Corresponding role assignments and removals

- **Simplified SoD rules**  
  A small ruleset that flags high-risk role combinations (e.g., AP clerk + AP manager) without replicating the full SAP GRC engine.

- **Operational metrics**  
  Python-based reports that compute:
  - Ticket volume and throughput  
  - SLA adherence by priority and request type  
  - Reopen rates  
  - counts and distribution of critical access changes and SoD-flagged tickets

- **Audit evidence packages**  
  Bundled outputs that show:
  - Who changed what, when, and under which ticket  
  - Which users held critical roles during a period  
  - How terminations and firefighter requests were processed

The emphasis is on data structures, workflows, and analytical outputs that resemble real SAP security operations.

---

## Out of Scope and Limitations

To keep the project focused and safe:

- No connection to any real SAP system or MedCare environment.
- All datasets are fully synthetic and do not contain real employee, customer, or vendor data.
- No attempt to recreate full SAP GRC Access Control or a complete SoD rule library.
- Automation is limited to:
  - CSV-based data manipulation  
  - Python scripts and simple notebooks  
  not full ITSM or IAM orchestration.

---

