# Shopee API: 7 endpoints with pricing and code examples

Call 7 Shopee endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`shopee/categories`](../models/shopee/categories.md) | List the full category hierarchy for a specific regional Shopee store. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Fcategories#inspect) |
| [`shopee/flash-sales`](../models/shopee/flash-sales.md) | List flash sale products displayed on the home page of a regional Shopee store. Takes an optional country code and an optional session… | [$0.025397 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Fflash-sales#inspect) |
| [`shopee/home-feed`](../models/shopee/home-feed.md) | List products featured in the Daily Discover home page feed across supported Shopee country stores. Returns platform metrics including… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Fhome-feed#inspect) |
| [`shopee/official-shops`](../models/shopee/official-shops.md) | List official brand shops for a specific Shopee regional market using country codes. Returns 100 shops per page with brand names, store… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Fofficial-shops#inspect) |
| [`shopee/search-suggest`](../models/shopee/search-suggest.md) | Get autocomplete search query recommendations and their platform rankings for a keyword on Shopee regional marketplaces. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Fsearch-suggest#inspect) |
| [`shopee/search/facets`](../models/shopee/search/facets.md) | Get the category facets Shopee shows for a search keyword, to see which categories a query maps to on each site. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=shopee%2Fsearch%2Ffacets#inspect) |
| [`shopee/trending-searches`](../models/shopee/trending-searches.md) | List current trending search terms across regional Shopee marketplaces by country code. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=shopee%2Ftrending-searches#inspect) |

## Quick start

[Preview `shopee/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=shopee%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
