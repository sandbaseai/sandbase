# CoinPaprika API: 4 endpoints with pricing and code examples

Call 4 CoinPaprika endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coinpaprika/coin-detail`](../models/coinpaprika/coin-detail.md) | Fetching descriptive and technical metadata for a cryptocurrency by CoinPaprika coin_id. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=coinpaprika%2Fcoin-detail#inspect) |
| [`coinpaprika/coin-ticker`](../models/coinpaprika/coin-ticker.md) | Fetching real-time USD pricing and market metrics for a specific cryptocurrency. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=coinpaprika%2Fcoin-ticker#inspect) |
| [`coinpaprika/global-stats`](../models/coinpaprika/global-stats.md) | Checking overall crypto market capitalization, 24h volume, and BTC dominance. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=coinpaprika%2Fglobal-stats#inspect) |
| [`coinpaprika/search-coins`](../models/coinpaprika/search-coins.md) | Finding CoinPaprika coin_id slugs (like 'btc-bitcoin') for a token name or ticker symbol. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=coinpaprika%2Fsearch-coins#inspect) |

## Quick start

[Preview `coinpaprika/coin-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coinpaprika%2Fcoin-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinpaprika/coin-detail", "coin_id": "btc-bitcoin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
