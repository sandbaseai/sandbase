# Office of the Comptroller API: 3 endpoints with pricing and code examples

Call 3 Office of the Comptroller endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`occ/list-bulletins`](../models/occ/list-bulletins.md) | Checking recent Office of the Comptroller of the Currency banking bulletins and regulatory guidance. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=occ%2Flist-bulletins#inspect) |
| [`occ/list-news`](../models/occ/list-news.md) | Tracking OCC news releases, Comptroller speeches, congressional testimony, or OCC publications. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=occ%2Flist-news#inspect) |
| [`occ/search-enforcement-actions`](../models/occ/search-enforcement-actions.md) | Looking up OCC banking enforcement actions, civil money penalties, cease and desist orders, or prohibition orders. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=occ%2Fsearch-enforcement-actions#inspect) |

## Quick start

[Preview `occ/list-bulletins` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=occ%2Flist-bulletins) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "occ/list-bulletins"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
