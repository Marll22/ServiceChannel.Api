# ServiceChannel — Implementation & Setup Guide

## 1. Implementation Phases
1. **Location & Trade Matrix Setup:** Import all retail/commercial Locations, define Trades/Categories/Priorities, configure NTE thresholds, and rank preferred Providers per location/trade.
2. **Provider Onboarding:** Onboard external contractors onto ServiceChannel Provider Automation (mobile GPS check-in, rate cards, COI/compliance tracking).
3. **Financial & Proposal Controls:** Configure Proposal approval thresholds, automated Invoice audit rules, GL coding, and ERP AP integration.
4. **API & Webhook Setup:** Register OAuth 2.0 application (requires Subscriber Super Admin or Provider Admin), test in **Sandbox2** environment, configure `/NotificationWebHooks`, and promote to **Production**.
5. **Pilot & Chain-Wide Rollout:** Pilot with a regional district of stores, verify dispatch/check-in/invoicing SLA compliance, and roll out chain-wide.

## Verified Sources
- https://developer.servicechannel.com/basics/introduction/overview/
- https://developer.servicechannel.com/guides/wh/create-a-webhook/