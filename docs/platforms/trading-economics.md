# Trading Economics API: 4 endpoints with pricing and code examples

Call 4 Trading Economics endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tradingeconomics/get-indicator`](../models/tradingeconomics/get-indicator.md) | Read the latest print, the next release date and the recent consensus/actual pairs for one indicator; use the returned symbol with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tradingeconomics%2Fget-indicator#inspect) |
| [`tradingeconomics/get-indicator-history`](../models/tradingeconomics/get-indicator-history.md) | Get the time series of an indicator, its TE forecast path, or the history of consensus-vs-actual for one release series (US CPI: 'cpi… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tradingeconomics%2Fget-indicator-history#inspect) |
| [`tradingeconomics/get-market-history`](../models/tradingeconomics/get-market-history.md) | Pull historical market price series, closing values, and percentage changes by instrument symbol or page URL, interval, and span. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tradingeconomics%2Fget-market-history#inspect) |
| [`tradingeconomics/search`](../models/tradingeconomics/search.md) | Resolve a phrase like 'us cpi' or 'nonfarm payrolls' to a page URL and symbol; then call get_indicator with the URL or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tradingeconomics%2Fsearch#inspect) |

## Quick start

[Preview `tradingeconomics/get-indicator` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tradingeconomics%2Fget-indicator) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tradingeconomics/get-indicator", "country": "united-states", "indicator": "inflation-cpi"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
