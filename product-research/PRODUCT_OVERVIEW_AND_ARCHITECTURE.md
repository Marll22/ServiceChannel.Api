# ServiceChannel — Product Overview & Architecture

**Target @Marll22 Repository:** `Marll22/ServiceChannel.Api` (alongside `sc-workorders-mcp`, `FieldAdv.ServiceChannel.Webhooks`, `tap-servicechannel`)
**Category:** Multi-Site Facilities Management & Contractor Dispatch Marketplace (Fortive)
**Primary Industries:** Multi-Site Retail, Restaurants/QSR, Grocery, Banking Branches, Commercial Chains, Healthcare Clinics

## 1. Core Architecture & Data Model
ServiceChannel is purpose-built for **outsourced multi-site facilities management**—connecting **Subscribers** (multi-location brands) with **Providers** (external trade contractors) across automated work order dispatch, NTE (Not-To-Exceed) cost controls, proposals, and electronic invoicing.

### Primary Entities (verified from `developer.servicechannel.com` & unpacked SDKs)
- **Work Orders:** Trade/Category, Priority, SLA/ETA, NTE (Not-To-Exceed) limits, GPS Check-In/Check-Out, Resolution Codes, and Status/Extended Status transitions.
- **Locations & Assets:** Store/site profiles, hours, trade-specific provider ranking/dispatch matrices, and tagged store equipment.
- **Proposals & Invoices:** Contractor quote/proposal approval workflows (`Proposals`), electronic invoice submission, automated NTE/rate-card audit, and ERP AP export (`Invoices`).
- **Webhooks (`/NotificationWebHooks`):** Fine-grained event subscriptions (single object, criteria-matched, multi-object, or all ServiceChannel events).

## 2. Standout Differentiators for Nuvolo Bot to Study
1. **Two-Sided Subscriber / Provider Architecture:** Dual-persona API permissions (Subscriber Super Admin vs. Provider Automation Admin) with automated contractor dispatch, GPS check-in verification, and NTE/proposal/invoice auditing.
2. **Criteria-Filtered Webhooks (`/NotificationWebHooks`):** Subscribers/providers can filter webhook subscriptions by object type and matching criteria before delivery.
3. **Rich Public Integration Ecosystem:** Official Swagger v3, OAuth 2.0 middleware (`AspNet.Security.OAuth.ServiceChannel`), Singer ETL tap (`tap-servicechannel`), n8n node (`n8n-nodes-servicechannel`), MCP server (`sc-workorders-mcp`), and Python/C# SDKs.

## Verified Sources
- https://developer.servicechannel.com/basics/introduction/overview/
- https://developer.servicechannel.com/guides/wh/create-a-webhook/
- https://developer.servicechannel.com/swagger/index.html