# Craigslist API: 5 endpoints with pricing and code examples

Call 5 Craigslist endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`craigslist/areas`](../models/craigslist/areas.md) | List Craigslist regional site locations, host subdomains, coordinates, and subarea divisions, with an optional limit parameter. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=craigslist%2Fareas#inspect) |
| [`craigslist/categories`](../models/craigslist/categories.md) | List all Craigslist subcategories at their lowest level alongside their three-letter codes and parent section names. Accepts an optional… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=craigslist%2Fcategories#inspect) |
| [`craigslist/posting-detail`](../models/craigslist/posting-detail.md) | Look up comprehensive data for an individual Craigslist listing using its post URL or 22-character listing ID. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=craigslist%2Fposting-detail#inspect) |
| [`craigslist/search`](../models/craigslist/search.md) | Search Craigslist classified ads by keyword, category, and regional city subdomain. Retrieve matching listings with prices, geographic… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=craigslist%2Fsearch#inspect) |
| [`craigslist/search-suggest`](../models/craigslist/search-suggest.md) | Get autocomplete query suggestions for partial terms entered into the Craigslist search box. Accepts a search prefix string and an… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=craigslist%2Fsearch-suggest#inspect) |

## Quick start

[Preview `craigslist/areas` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=craigslist%2Fareas) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "craigslist/areas"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
