# DealSea API: 4 endpoints with pricing and code examples

Call 4 DealSea endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dealsea/get-deal`](../models/dealsea/get-deal.md) | After a listing, or when the user pastes a dealsea.com/view-deal/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealsea%2Fget-deal#inspect) |
| [`dealsea/list-category-deals`](../models/dealsea/list-category-deals.md) | For deals in a product area (electronics, laptops, TVs, shoes, kitchen ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealsea%2Flist-category-deals#inspect) |
| [`dealsea/list-deals`](../models/dealsea/list-deals.md) | Start here for today's deals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealsea%2Flist-deals#inspect) |
| [`dealsea/search-deals`](../models/dealsea/search-deals.md) | When the user names a product, brand or kind of item. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealsea%2Fsearch-deals#inspect) |

## Quick start

[Preview `dealsea/get-deal` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dealsea%2Fget-deal) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dealsea/get-deal", "deal_id": "2001155"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
