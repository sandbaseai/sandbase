# Etimad API: 6 endpoints with pricing and code examples

Call 6 Etimad endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`etimad/get-tender`](../models/etimad/get-tender.md) | After search_tenders, to read one tender's full public notice. | about $0.01 per call |
| [`etimad/list-lookups`](../models/etimad/list-lookups.md) | To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects filters, or to map an id… | about $0.01 per call |
| [`etimad/search-announcements`](../models/etimad/search-announcements.md) | To list direct-buy / limited-tender notices, which are not in search_tenders. | about $0.01 per call |
| [`etimad/search-future-projects`](../models/etimad/search-future-projects.md) | To see procurement an agency plans to tender, before a tender is published. | about $0.01 per call |
| [`etimad/search-prequalifications`](../models/etimad/search-prequalifications.md) | To list pre-qualification invitations (a separate surface from tenders and announcements). | about $0.01 per call |
| [`etimad/search-tenders`](../models/etimad/search-tenders.md) | To find tenders by keyword/filters or to resolve a 12-digit reference number to its tender_id_string before calling get_tender. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/get-tender", "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ=="}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
