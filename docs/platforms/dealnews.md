# DealNews API: 5 endpoints with pricing and code examples

Call 5 DealNews endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dealnews/find-stores`](../models/dealnews/find-stores.md) | Before store_deals or store_coupons when the store name is ambiguous (Best Buy vs Best Buy Mobile), or to find a store's DealNews id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealnews%2Ffind-stores#inspect) |
| [`dealnews/get-deal`](../models/dealnews/get-deal.md) | After trending_deals, search_deals or store_deals, or when the user pastes a dealnews.com deal link, to read the full deal and check its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealnews%2Fget-deal#inspect) |
| [`dealnews/search-deals`](../models/dealnews/search-deals.md) | Search active deal listings by keyword query. Retrieve prices, merchants, expiration dates, and links with optional sorting and cursor… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealnews%2Fsearch-deals#inspect) |
| [`dealnews/store-deals`](../models/dealnews/store-deals.md) | Pull active deals, expiration dates, and metadata for a single retailer by providing a store name, ID, or URL, with optional sort order. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealnews%2Fstore-deals#inspect) |
| [`dealnews/trending-deals`](../models/dealnews/trending-deals.md) | Today's best or trending deals across all stores. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dealnews%2Ftrending-deals#inspect) |

## Quick start

[Preview `dealnews/find-stores` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dealnews%2Ffind-stores) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dealnews/find-stores", "query": "best buy"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
