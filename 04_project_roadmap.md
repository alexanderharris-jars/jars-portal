# JARS Portal Project Roadmap

## Phase 1: Foundation (Completed)
- Scaffolded Next.js decoupled frontend.
- Scaffolded Python Flask API backend.
- Configured MySQL database (`jars_portal`) with `employees`, `employment_details`, and `form_submissions` schema.
- Implemented provider-agnostic Authentication (NextAuth + Entra ID SSO).
- Built Python Auth Middleware to secure API routes.
- Built initial Onboarding UI and mapped to Python backend.
- Integrated automated UPN generation and Microsoft Graph API Entra ID user provisioning.

## Phase 2: Complete Onboarding (Up Next)
- **ClickUp Task Automation:** Map the Python backend to ClickUp API to generate tasks based on the Role Matrix (e.g., Compliance, IT, HR).
- **SharePoint Automation:** Re-integrate logic to auto-generate employee document folders.
- **Refinement:** Ensure all necessary custom fields from the legacy process are accommodated.

## Phase 3: Offboarding & Role Changes
- **Next.js UI:** Create Offboarding and Role Change forms.
- **Backend Logic (Offboarding):** Automate Azure AD deactivation, revoke SSO access, and trigger SharePoint archival.
- **Backend Logic (Role Change):** Handle SharePoint folder migrations, title updates in Azure, and trigger downstream permission shifts.

## Phase 4: Dynamic Reporting Engine
- **Data Connectivity:** Hook the portal into Snowflake / Microsoft Fabric.
- **Static Dashboards:** Replicate the mandatory baseline dashboards (Sales, Backstock, Pay, Heat Maps, etc.).
- **AI Ad-Hoc Reports:** Implement the AI agent and secure database schema cheatsheet for natural language queries.
- **Automation Triggers:** Setup Cron-based email deliveries and Real-Time Event Alerts.
