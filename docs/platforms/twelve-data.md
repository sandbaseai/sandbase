# Twelve Data API: 4 endpoints with pricing and code examples

Call 4 Twelve Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`twelvedata/prices-latest`](../models/twelvedata/prices-latest.md) | Read one number, the latest trade or the most recent available price, for one symbol. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=twelvedata%2Fprices-latest#inspect) |
| [`twelvedata/prices-quote`](../models/twelvedata/prices-quote.md) | Read the latest quote for one stock, forex pair, or cryptocurrency: open, high, low, close, volume, change, and the 52-week range. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=twelvedata%2Fprices-quote#inspect) |
| [`twelvedata/prices-series`](../models/twelvedata/prices-series.md) | Read OHLCV history for one symbol at an interval from 1min to 1month. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=twelvedata%2Fprices-series#inspect) |
| [`twelvedata/symbols-search`](../models/twelvedata/symbols-search.md) | Resolve a company name or ticker fragment to Twelve Data symbols, with exchange, MIC, currency, and instrument type. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=twelvedata%2Fsymbols-search#inspect) |

## Quick start

[Preview `twelvedata/prices-latest` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=twelvedata%2Fprices-latest) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twelvedata/prices-latest", "symbol": "AAPL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
