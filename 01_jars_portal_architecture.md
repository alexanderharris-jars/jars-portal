# JARS Portal Architecture & Overview

## 1. System Purpose
A centralized, secure intranet portal acting as the operational foundation for JARS Cannabis. It houses critical operations, initially focusing on Personnel Management (Onboarding/Offboarding) and Dynamic Reporting.

## 2. Network & Security
- **Hosting:** Deployed strictly on the corporate LAN (inaccessible from the outside world).
- **Physical Security:** Hardware redundancy required; primary server located in Phoenix, backup server at Distro. Both must be secured in physically inaccessible steel cages (up in ceilings/walls).
- **External HR API Bridge:** Architecture must support pushing/pulling webhooks to future third-party HR platforms (e.g., CSG/Seed) so the JARS Portal remains the master record of truth while keeping external systems synced.
- **Architecture Pattern:** API Gateway Layer.
  - Internal LAN continuously polls the API.
  - Public-facing components push to the API.
  - The core application remains totally isolated.

## 3. Technology Stack
- **Frontend Interface:** Next.js (decoupled for future-proofing).
- **API / Backend Layer:** Python.
- **Application State Database:** MySQL (or PostgreSQL) for historical records, forms, and user states.
- **Reporting Database:** Snowflake / Microsoft Fabric (direct connection to original JARS tables).

## 4. User Roles & Access
- **Regular Users:** View-only access to standard portals/dashboards.
- **Admin:** Personnel management (Onboard, Offboard, Change processing).
- **Super Admin:** System configuration, Integration management, Platform Registry editing.