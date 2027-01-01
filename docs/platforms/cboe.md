# Cboe API: 3 endpoints with pricing and code examples

Call 3 Cboe endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cboe/get-daily-market-stats`](../models/cboe/get-daily-market-stats.md) | Inspecting Cboe daily put/call ratios (total, index, equity, ETP, VIX, SPX) and options contract volume/open interest for a given trading… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=cboe%2Fget-daily-market-stats#inspect) |
| [`cboe/get-index-history`](../models/cboe/get-index-history.md) | Retrieving latest or historical daily OHLC/close readings for Cboe VIX and related volatility indices. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=cboe%2Fget-index-history#inspect) |
| [`cboe/search-options-symbols`](../models/cboe/search-options-symbols.md) | Looking up whether an equity, ETF, or index has Cboe-listed options, along with its Designated Primary Market-Maker (DPM), trading… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cboe%2Fsearch-options-symbols#inspect) |

## Quick start

[Preview `cboe/get-daily-market-stats` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cboe%2Fget-daily-market-stats) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cboe/get-daily-market-stats", "date": "2026-12-11"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
