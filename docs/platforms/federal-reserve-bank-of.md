# Federal Reserve Bank of API: 4 endpoints with pricing and code examples

Call 4 Federal Reserve Bank of endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`newyorkfed/latest-rates`](../models/newyorkfed/latest-rates.md) | Checking current US benchmark overnight funding rates (SOFR, Effective Federal Funds Rate, OBFR) and volumes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=newyorkfed%2Flatest-rates#inspect) |
| [`newyorkfed/rate-history`](../models/newyorkfed/rate-history.md) | Fetching a time series of recent SOFR, EFFR, or OBFR daily rates and transaction volumes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=newyorkfed%2Frate-history#inspect) |
| [`newyorkfed/repo-operations`](../models/newyorkfed/repo-operations.md) | Monitoring NY Fed Overnight Reverse Repo (ON RRP) or Standing Repo Facility volumes and offering rates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=newyorkfed%2Frepo-operations#inspect) |
| [`newyorkfed/treasury-operations`](../models/newyorkfed/treasury-operations.md) | Inspecting NY Fed outright Treasury purchases or sales, settlement dates, and par amounts submitted/accepted. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=newyorkfed%2Ftreasury-operations#inspect) |

## Quick start

[Preview `newyorkfed/latest-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=newyorkfed%2Flatest-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newyorkfed/latest-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
