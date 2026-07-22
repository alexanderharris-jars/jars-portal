# JARS Personnel Management Framework

## 1. Core Objectives
Automate and track employee onboarding, offboarding, and role changes, ensuring seamless access provisioning and revocation across all software platforms.

## 2. Platform & Role Registry (Database)
- Maintain a database of all software platforms utilized by JARS.
- Map platforms and permissions to specific JARS Job Titles / Roles.
- Allows Super Admins to edit mappings as company tech stack evolves.

## 3. Workflow Integrations
- **Microsoft Azure / Active Directory:** Auto-pull requester details. Create, update, or delete accounts.
- **ClickUp:** Auto-generate onboarding/offboarding tasks by role (e.g., Alarm.com access, Dutchie, Insurance, Fleet/Samsara) and assign to respective departments.
- **SharePoint:** Auto-create employee folders/files upon onboarding (designed to hold interview forms, agreements, write-ups). Auto-move folders to 'Inactive' upon offboarding.

## 6. ClickUp System Governance (API Compliance)
Any integration or task creation pushed to ClickUp MUST adhere to JARS' strict workspace rules:
- **Cross-Department Requests & Dependencies:** Must be routed strictly to designated shared folders.
- **Private Folders:** If the API provisions restricted spaces, it MUST automatically include mandatory leadership users (e.g., Anastas, Ronnie, Alex).
- **AI NoteTaker:** Ensure spaces/tasks do not interfere with or bypass the mandatory AI NoteTaker bots.
- **Template Adherence:** As noted above, never create tasks without fulfilling all template custom fields.

## 4. Forms & Historical Data
- **Data Retention:** All submissions saved to the internal database for historical auditing and live updating.
- **Onboarding Form:** Includes explicit Start Date (if not ASAP). Generates automated ready-to-start emails to specific store managers by reading Microsoft Titles (e.g., "AZAC") and mapping them to the correct generic store email addresses.
- **Offboarding Form:** 
  - Offboard Date (editable post-submission to re-trigger automation).
  - Type: Voluntary / Involuntary.
  - Email Routing: Option to convert email to a shared mailbox and assign to a successor.
  - Unnecessary fields removed (Phone number, request for someone else, attachments).

## 5. Baseline Task Generation Matrix
This matrix dictates the initial ClickUp tasks that must be programmatically generated based on the onboarded employee's role.

| Task | Applicable Roles | Assigned Department | Required Task Description Fields |
|---|---|---|---|
| Obtain Finger Prints | All | Compliance | First/Last Name, Office, Title, Dept |
| Create Duchie Profile | All | Compliance | First/Last Name, Office, Title, Dept |
| Link Facility Agent (FA) Card | All | Compliance | First/Last Name, Office, Title, Dept |
| Grant Door Access | All | Information Technology | First/Last Name, Office, Title, Dept |
| Fire Ready to Start Email | All | Human Resources | First/Last Name, Office, Title, Dept |
| Onboarding Store Keys | Retail Store Mgr / Asst Mgr / Sales Team Lead | Compliance | First/Last Name, Office, Title, Dept |
| Generate Dutchie Pin | Retail Store Mgr / Asst Mgr / Sales Team Lead | Compliance | First/Last Name, Office, Title, Dept |
| Create Samsara Account | Retail Store Mgr / Asst Mgr | Compliance | First/Last Name, Office, Title, Dept |
| Onboard to Cima | Retail Store Mgr / Asst Mgr / Sales Team Lead | Information Technology | First/Last Name, Office, Title, Dept |
| Create AlpineIQ Account | Retail Store Mgr / Asst Mgr / Sales Team Lead | Information Technology | First/Last Name, Office, Title, Dept |
| Setup Manager Workstation | Retail Store Manager | Information Technology | N/A |
| Create Dutchie Delivery Profile| Retail Delivery Associate | Compliance | First/Last Name, Office, Title, Dept |
| Add to Auto Insurance Policy | Retail Delivery Associate | Compliance | First/Last Name, Office, Title, Dept |
| Create SamSara Driver Profile | Retail Delivery Associate | Delivery & Dispatch | First/Last Name, Office, Title, Dept |
| Create Onfleet Driver Profile | Retail Delivery Associate | Delivery & Dispatch | First/Last Name, Office, Title, Dept |