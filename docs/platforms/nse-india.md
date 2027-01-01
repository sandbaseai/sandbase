# NSE India API: 9 endpoints with pricing and code examples

Call 9 NSE India endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nseindia/announcements`](../models/nseindia/announcements.md) | Filings for a known symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fannouncements#inspect) |
| [`nseindia/corporate-actions`](../models/nseindia/corporate-actions.md) | Dividend and action history for a known symbol; the full history NSE posts, newest first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fcorporate-actions#inspect) |
| [`nseindia/financial-results`](../models/nseindia/financial-results.md) | Results history for a known symbol, latest quarter first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Ffinancial-results#inspect) |
| [`nseindia/historical-prices`](../models/nseindia/historical-prices.md) | Past prices for a known symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fhistorical-prices#inspect) |
| [`nseindia/index-constituents`](../models/nseindia/index-constituents.md) | A whole index at once: NIFTY 50, NIFTY BANK, NIFTY IT, ... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Findex-constituents#inspect) |
| [`nseindia/indices`](../models/nseindia/indices.md) | Discover index names for `index_constituents`, or get the market overview in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Findices#inspect) |
| [`nseindia/quote`](../models/nseindia/quote.md) | One known NSE symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fquote#inspect) |
| [`nseindia/search`](../models/nseindia/search.md) | Start here when you have a company name and need its NSE symbol for every other function. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fsearch#inspect) |
| [`nseindia/shareholding-pattern`](../models/nseindia/shareholding-pattern.md) | Ownership split for a known symbol; `quarters` selects how many recent quarter-ends (default 5, max 40). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nseindia%2Fshareholding-pattern#inspect) |

## Quick start

[Preview `nseindia/announcements` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nseindia%2Fannouncements) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nseindia/announcements", "symbol": "RELIANCE"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
