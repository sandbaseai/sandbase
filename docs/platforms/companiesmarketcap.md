# CompaniesMarketCap API: 4 endpoints with pricing and code examples

Call 4 CompaniesMarketCap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`companiesmarketcap/get-company`](../models/companiesmarketcap/get-company.md) | Getting detailed market cap metrics, sector tags, and multi-year market cap history for a specific public company. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=companiesmarketcap%2Fget-company#inspect) |
| [`companiesmarketcap/list-categories`](../models/companiesmarketcap/list-categories.md) | Comparing public market capitalization across industry sectors or finding a category path for list_top_companies. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=companiesmarketcap%2Flist-categories#inspect) |
| [`companiesmarketcap/list-countries`](../models/companiesmarketcap/list-countries.md) | Comparing total public equity market capitalization across countries or finding a country's ranking path for list_top_companies. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=companiesmarketcap%2Flist-countries#inspect) |
| [`companiesmarketcap/list-top-companies`](../models/companiesmarketcap/list-top-companies.md) | Ranking the largest public companies globally, by financial metric, or within a specific country or industry sector. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=companiesmarketcap%2Flist-top-companies#inspect) |

## Quick start

[Preview `companiesmarketcap/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=companiesmarketcap%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companiesmarketcap/get-company", "slug": "apple"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
