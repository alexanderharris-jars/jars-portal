# JARS Dynamic Reporting Engine

## 1. Core Objectives
Replace limited Looker, PowerBI, and Power Automate workflows with a centralized, highly flexible reporting suite connected directly to the stable Snowflake/Fabric original tables.

## 2. The 4 Pillars of Reporting

### Pillar 1: AI-Prompted Ad-Hoc Reports
- Users can prompt natural language queries to extract on-the-fly data.
- Utilizes an AI agent mapped to a secure database schema cheatsheet.
- Bypasses endpoint limitations of previous tools.

### Pillar 2: Static Dashboards
- Standardized, consistent metrics for leadership and store management.
- **Mandatory Baseline Dashboards (to replicate existing PowerBI/Looker):** 
  - Sales by X (by location, master category, order source, total revenue, COGS)
  - Backstock vs. Sales Floor
  - Pay by Bank
  - Demographic Heat Maps (Age/Gender)
  - Audit Tracker
  - Discount Performance
  - Fulfillment Metrics
  - Product Catalog Masters & Purchasing AZ

### Pillar 3: Scheduled Automation
- Cron-based delivery of specific reports to specific roles/users.
- Example: Backstock vs. Sales Floor reports delivered daily at Open and Midday.

### Pillar 4: Real-Time Event Triggers
- Automated email alerts dispatched immediately upon specific database criteria being met.
- Example: 100% discount applied -> email triggered to leadership within 5 minutes.

## 3. Implementation Steps
- Update all existing data models to point to the new Snowflake/Fabric source.
- Ingest current Looker/PowerBI required reports lists from the JARS team to establish the baseline.
- Ensure complete reporting flexibility without requiring store-level personnel to manually aggregate data.