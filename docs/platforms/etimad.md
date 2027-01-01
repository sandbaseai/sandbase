# Etimad API: 6 endpoints with pricing and code examples

Call 6 Etimad endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`etimad/get-tender`](../models/etimad/get-tender.md) | After search_tenders, to read one tender's full public notice. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Fget-tender#inspect) |
| [`etimad/list-lookups`](../models/etimad/list-lookups.md) | To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects filters, or to map an id… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Flist-lookups#inspect) |
| [`etimad/search-announcements`](../models/etimad/search-announcements.md) | To list direct-buy / limited-tender notices, which are not in search_tenders. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Fsearch-announcements#inspect) |
| [`etimad/search-future-projects`](../models/etimad/search-future-projects.md) | To see procurement an agency plans to tender, before a tender is published. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Fsearch-future-projects#inspect) |
| [`etimad/search-prequalifications`](../models/etimad/search-prequalifications.md) | To list pre-qualification invitations (a separate surface from tenders and announcements). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Fsearch-prequalifications#inspect) |
| [`etimad/search-tenders`](../models/etimad/search-tenders.md) | To find tenders by keyword/filters or to resolve a 12-digit reference number to its tender_id_string before calling get_tender. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=etimad%2Fsearch-tenders#inspect) |

## Quick start

[Preview `etimad/get-tender` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=etimad%2Fget-tender) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/get-tender", "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ=="}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
