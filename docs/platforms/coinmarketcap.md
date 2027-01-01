# CoinMarketCap API: 1 endpoints with pricing and code examples

Call 1 CoinMarketCap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coinmarketcap/listings`](../models/coinmarketcap/listings.md) | List the top cryptocurrencies ranked by CoinMarketCap with their current prices, market capitalization, and trading metrics. Accepts an… | [variable (reference: $0.054)](https://sandbaseai.github.io/cli/?model=coinmarketcap%2Flistings#inspect) |

## Quick start

[Preview `coinmarketcap/listings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coinmarketcap%2Flistings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinmarketcap/listings", "limit": 5}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
