# Frankfurter ECB Exchange Rates API: 3 endpoints with pricing and code examples

Call 3 Frankfurter ECB Exchange Rates endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`frankfurter/currencies`](../models/frankfurter/currencies.md) | Use to discover valid 3-letter currency codes before querying latest_rates or historical_rates. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=frankfurter%2Fcurrencies#inspect) |
| [`frankfurter/historical-rates`](../models/frankfurter/historical-rates.md) | Use to look up historical ECB FX rates on a specific date. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=frankfurter%2Fhistorical-rates#inspect) |
| [`frankfurter/latest-rates`](../models/frankfurter/latest-rates.md) | Use to get current ECB FX rates or convert an amount from a base currency into one or more target currencies. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=frankfurter%2Flatest-rates#inspect) |

## Quick start

[Preview `frankfurter/currencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=frankfurter%2Fcurrencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "frankfurter/currencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
