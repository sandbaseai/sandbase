# Slickdeals API: 6 endpoints with pricing and code examples

Call 6 Slickdeals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`slickdeals/category-deals`](../models/slickdeals/category-deals.md) | Browsing current deals in a product category, or when the user pastes a slickdeals.net category URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=slickdeals%2Fcategory-deals#inspect) |
| [`slickdeals/deal`](../models/slickdeals/deal.md) | Fetch one Slickdeals deal by URL and get title, price, list price, store, coupon code, score, views, comments, and description in one… | [variable (reference: $0.00213)](https://sandbaseai.github.io/cli/?model=slickdeals%2Fdeal#inspect) |
| [`slickdeals/frontpage-deals`](../models/slickdeals/frontpage-deals.md) | Today's best or trending deals across all stores, or the newest frontpage deals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=slickdeals%2Ffrontpage-deals#inspect) |
| [`slickdeals/get-deal`](../models/slickdeals/get-deal.md) | After frontpage_deals or search_deals, or when the user pastes a slickdeals.net/f/ link, to check a deal's price, code, popularity and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=slickdeals%2Fget-deal#inspect) |
| [`slickdeals/search`](../models/slickdeals/search.md) | Search Slickdeals deals by keyword with optional sort, price, discount, and page filters and get title, price, list price, store, score,… | [variable (reference: $0.00213)](https://sandbaseai.github.io/cli/?model=slickdeals%2Fsearch#inspect) |
| [`slickdeals/search-deals`](../models/slickdeals/search-deals.md) | Search Slickdeals deal threads by keyword query. Retrieve up to 25 matching community deals sorted newest first from thread titles and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=slickdeals%2Fsearch-deals#inspect) |

## Quick start

[Preview `slickdeals/category-deals` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=slickdeals%2Fcategory-deals) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "slickdeals/category-deals", "category": "motherboard"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
