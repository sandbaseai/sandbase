# Kraken API: 4 endpoints with pricing and code examples

Call 4 Kraken endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kraken/get-asset-pairs`](../models/kraken/get-asset-pairs.md) | Discovering tradable crypto pairs, minimum order sizes, tick sizes, leverage options, or fee schedules on Kraken. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kraken%2Fget-asset-pairs#inspect) |
| [`kraken/get-assets`](../models/kraken/get-assets.md) | Checking asset codes, display precision, collateral valuation, or margin rates on Kraken. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=kraken%2Fget-assets#inspect) |
| [`kraken/get-ohlc`](../models/kraken/get-ohlc.md) | Retrieving historical price candles, VWAP, and volume bars for charting or backtesting. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=kraken%2Fget-ohlc#inspect) |
| [`kraken/get-ticker`](../models/kraken/get-ticker.md) | Checking live spot prices, spreads, or 24-hour trading volume on Kraken. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=kraken%2Fget-ticker#inspect) |

## Quick start

[Preview `kraken/get-asset-pairs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kraken%2Fget-asset-pairs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kraken/get-asset-pairs", "pair": "XBTUSD"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
