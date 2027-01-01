# BidNet Direct API: 5 endpoints with pricing and code examples

Call 5 BidNet Direct endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bidnet/get-solicitation`](../models/bidnet/get-solicitation.md) | Read the detail of a solicitation found through `search_solicitations`, or of a pasted bidnetdirect.com solicitation URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidnet%2Fget-solicitation#inspect) |
| [`bidnet/list-agencies`](../models/bidnet/list-agencies.md) | Enumerate the buyers (school districts, cities, counties, utilities) that post through a state purchasing group. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidnet%2Flist-agencies#inspect) |
| [`bidnet/list-categories`](../models/bidnet/list-categories.md) | Look up a sector's `category_id` or compare open-bid volume across sectors. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidnet%2Flist-categories#inspect) |
| [`bidnet/list-locations`](../models/bidnet/list-locations.md) | Look up a state's `location_id` or compare open-bid volume across states. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidnet%2Flist-locations#inspect) |
| [`bidnet/search-solicitations`](../models/bidnet/search-solicitations.md) | Find solicitations by keyword, state or category; pass a row's `id` and `kind` (or `detail_url`) to `get_solicitation`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bidnet%2Fsearch-solicitations#inspect) |

## Quick start

[Preview `bidnet/get-solicitation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bidnet%2Fget-solicitation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/get-solicitation", "id": "0000446401"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
