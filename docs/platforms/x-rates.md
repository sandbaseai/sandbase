# X-Rates API: 7 endpoints with pricing and code examples

Call 7 X-Rates endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`x-rates/24h-percent-changes`](../models/x-rates/24h-percent-changes.md) | Extracts the 'Percent Change in the Last 24 Hours' widget data for major currency pairs from the homepage. Returns ~8 major pairs with… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2F24h-percent-changes#inspect) |
| [`x-rates/convert-currency`](../models/x-rates/convert-currency.md) | Performs a currency conversion from one currency to another for a given amount. Returns the converted value and a text representation.… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fconvert-currency#inspect) |
| [`x-rates/current-rates-table`](../models/x-rates/current-rates-table.md) | Fetches the current exchange rates table for a given base currency against all other supported currencies. Returns rate and inverse rate… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fcurrent-rates-table#inspect) |
| [`x-rates/graph-data`](../models/x-rates/graph-data.md) | Returns exchange rate trend data points for a currency pair for the current year, suitable for generating graphs. Each data point contains… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fgraph-data#inspect) |
| [`x-rates/historical-rates-table`](../models/x-rates/historical-rates-table.md) | Fetches historical exchange rates for a base currency against all supported currencies on a specific date. The date must be in ISO… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fhistorical-rates-table#inspect) |
| [`x-rates/monthly-average`](../models/x-rates/monthly-average.md) | Retrieves monthly average exchange rates for a specific currency pair for a given year. Returns up to 12 monthly data points with the… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fmonthly-average#inspect) |
| [`x-rates/supported-currencies`](../models/x-rates/supported-currencies.md) | Retrieves the full list of supported currencies and their codes from x-rates.com. Returns approximately 54 currencies with their display… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=x-rates%2Fsupported-currencies#inspect) |

## Quick start

[Preview `x-rates/24h-percent-changes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=x-rates%2F24h-percent-changes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-rates/24h-percent-changes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
