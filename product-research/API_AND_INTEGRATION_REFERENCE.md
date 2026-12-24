# ServiceChannel — API & Integration Reference

## 1. Version, Environments & Auth (verified from `developer.servicechannel.com`)
- **Current Stable Version:** `v3` (RESTful, stateless, JSON; supports `GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
- **Environments:** **Sandbox2** (testing) and **Production** (live).
- **Authentication:** **OAuth 2.0** (`Authorization: Bearer <access_token>`) with registered app credentials.
- **Swagger UI:** `https://developer.servicechannel.com/swagger/index.html` (saved in `specs/servicechannel-swagger-index.html`).
- **Webhooks:** `POST /NotificationWebHooks` (requires Subscriber Super Admin or Provider Automation Admin role).

## 2. Collected Public Code
Saved in `product-research/code/`:
- `code/n8n-nodes-servicechannel/` — Unpacked npm `n8n-nodes-servicechannel@0.1.5` (Work Orders, Invoices, Proposals n8n connector).
- `code/servicechannel-python-gitlab/` — Unpacked GitLab `harrytotwojstary/servicechannel_python_client` (Python client with OAuth auth & work order tests).

Forked in `@Marll22`: `ServiceChannel.Api`, `sc-workorders-mcp`, `FieldAdv.ServiceChannel.Webhooks`, `tap-servicechannel`.
Additional NuGet package found: `AspNet.Security.OAuth.ServiceChannel@11.0.1`.

## Verified Sources
- https://developer.servicechannel.com/basics/introduction/overview/
- https://developer.servicechannel.com/guides/wh/create-a-webhook/
- https://gitlab.com/harrytotwojstary/servicechannel_python_client