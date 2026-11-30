# CRM mapping: service selection → pipeline

Applies only to leads from the **homepage and /kontakt/**. Leads from service, product and pSEO pages are routed **as today**.

## Rules

| Customer selects | Pipeline | New-lead automation | Automatic quote |
|---|---|---|---|
| Elservice only | Service | As today | No (as today) |
| Laddbox only | Laddbox | As today (welcome SMS + email, alert if no quote sent within 4 h) | **No** |
| Elcentral only | Elcentral | As today | **Yes, sent automatically** |
| Batterilagring only | Battery | As today | No (as today) |
| **Two or more services** | **Service** | As today for Service | No |

The field arrives as a list: `intresse: ["Laddbox", "Elcentral"]`. The values are exactly `Elservice`, `Laddbox`, `Elcentral`, `Batterilagring`. Rule of thumb: one value → that service's pipeline; more than one value → Service pipeline. Keep the full list on the deal so the person handling it can see everything the customer selected.

## Open question (Julius decides)

**Which quote is sent automatically for Elcentral?**
`[GAP]` Which quote template and price, and is it sent by SMS, email or both? Needed before the automation is switched on.

## Edge cases

- Empty or missing `intresse` (e.g. an old cached page): route as today.
- How the CRM picks a pipeline for web leads today is not visible from the website. `[GAP]` for whoever builds the mapping.
- Laddbox automation (decision 2026-10-22): new Laddbox leads skip the Inbox and land in Offert. No change to that.
