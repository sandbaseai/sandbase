# XE API: 13 endpoints with pricing and code examples

Call 13 XE endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`xe/all-rates`](../models/xe/all-rates.md) | Get all mid-market exchange rates relative to USD. Returns a timestamp and a rates object mapping every supported currency code to its… | [$0.06 per call](https://sandbaseai.github.io/cli/?model=xe%2Fall-rates#inspect) |
| [`xe/convert`](../models/xe/convert.md) | A single pair's current rate or a converted amount. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Fconvert#inspect) |
| [`xe/convert-currency`](../models/xe/convert-currency.md) | Convert a specific amount from source to target currency. Returns the same structure as get_live_exchange_rate with the specified amount… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Fconvert-currency#inspect) |
| [`xe/currency-details`](../models/xe/currency-details.md) | Get the ISO 2-letter country code associated with a specific currency. Useful for mapping currencies to their issuing country. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Fcurrency-details#inspect) |
| [`xe/currency-profile`](../models/xe/currency-profile.md) | Reference facts about a currency. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Fcurrency-profile#inspect) |
| [`xe/currency-symbols`](../models/xe/currency-symbols.md) | Get metadata and classification for all supported currencies. Each currency includes flags for obsolete status, crypto classification, and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Fcurrency-symbols#inspect) |
| [`xe/historical-chart-data`](../models/xe/historical-chart-data.md) | Retrieve historical exchange rate data points for a currency pair. Returns multiple time-series batches at different intervals (daily,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Fhistorical-chart-data#inspect) |
| [`xe/historical-table`](../models/xe/historical-table.md) | What a rate was on a given day, or a whole day's table. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Fhistorical-table#inspect) |
| [`xe/list-currencies`](../models/xe/list-currencies.md) | Discover valid codes and slugs before calling the other functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Flist-currencies#inspect) |
| [`xe/live-exchange-rate`](../models/xe/live-exchange-rate.md) | Get the live mid-market exchange rate for a specific currency pair. Computes the cross-rate from USD-based rates. When amount is provided,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Flive-exchange-rate#inspect) |
| [`xe/live-rates`](../models/xe/live-rates.md) | Many rates against one base in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Flive-rates#inspect) |
| [`xe/popular-currency-pairings`](../models/xe/popular-currency-pairings.md) | Get popular currency pairings for a base currency with real-time rates and trend data including rate change, percentage change, and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=xe%2Fpopular-currency-pairings#inspect) |
| [`xe/rate-history`](../models/xe/rate-history.md) | Charting or trend analysis of one pair. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=xe%2Frate-history#inspect) |

## Quick start

[Preview `xe/all-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xe%2Fall-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/all-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
