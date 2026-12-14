# BidNet Direct API: 5 endpoints with pricing and code examples

Call 5 BidNet Direct endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`bidnet/get-solicitation`](../models/bidnet/get-solicitation.md) | Read the detail of a solicitation found through `search_solicitations`, or of a pasted bidnetdirect.com solicitation URL. | about $0.01 per call |
| [`bidnet/list-agencies`](../models/bidnet/list-agencies.md) | Enumerate the buyers (school districts, cities, counties, utilities) that post through a state purchasing group. | about $0.01 per call |
| [`bidnet/list-categories`](../models/bidnet/list-categories.md) | Look up a sector's `category_id` or compare open-bid volume across sectors. | about $0.01 per call |
| [`bidnet/list-locations`](../models/bidnet/list-locations.md) | Look up a state's `location_id` or compare open-bid volume across states. | about $0.01 per call |
| [`bidnet/search-solicitations`](../models/bidnet/search-solicitations.md) | Find solicitations by keyword, state or category; pass a row's `id` and `kind` (or `detail_url`) to `get_solicitation`. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/get-solicitation"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
