# JARS Portal - IAM & Operations Engine

This portal serves as the centralized Identity and Access Management (IAM) and operational hub for JARS Cannabis. It integrates Azure AD (Entra ID), SharePoint, and ClickUp to automate employee lifecycle events.

## Core Features
- **Automated Onboarding:** Provisions Azure identities, generates unique UPNs, creates SharePoint employee folders, and sends "Ready to Start" emails.
- **Hardened Offboarding:** One-click account deactivation in Entra ID and status updates in the local database.
- **Platform & Role Registry:** Administrative interface to map roles (e.g., Budtender) to specific software platforms.
- **Employee Directory:** Manage the active roster and calculate "provisioning deltas" during role transitions.
- **AI Reporting:** Natural language interface (Text-to-SQL) for querying operational data.

## Tech Stack
- **Frontend:** Next.js 16, NextAuth (Azure AD), Tailwind/CSS-in-JS.
- **Backend:** Flask (Python 3.x), MySQL, PyJWT (Entra ID validation).
- **Integrations:** Microsoft Graph API, Resend (Email), ClickUp API, OpenAI (GPT-4o).

## Setup Instructions

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. Configure `.env` (use `.env.example` as a template).
4. Initialize database: `mysql -u root -p < schema.sql`
5. Run: `python app.py`

### Frontend
1. `cd frontend`
2. `npm install`
3. Configure `.env.local` (Azure App Registration details required).
4. Run: `npm run dev`

## Current Status
- [x] Core IAM Engine & Auth
- [x] Onboarding/Offboarding Workflows
- [x] Registry & Directory UIs
- [x] AI Reporting Module
- [x] Security Middleware & Layout
- [ ] **Pending:** Populate ClickUp Workflow Matrix in `clickup_utils.py`.