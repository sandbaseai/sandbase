# Coinbase Exchange API: 10 endpoints with pricing and code examples

Call 10 Coinbase Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`coinbase-exchange/get-candles`](../models/coinbase-exchange/get-candles.md) | Backtests and price history, e.g. | about $0.01 per call |
| [`coinbase-exchange/get-currency`](../models/coinbase-exchange/get-currency.md) | Networks and precision of an asset before interpreting sizes or addresses. | about $0.01 per call |
| [`coinbase-exchange/get-order-book`](../models/coinbase-exchange/get-order-book.md) | Liquidity and spread at a point in time; use `depth` to bound the payload. | about $0.01 per call |
| [`coinbase-exchange/get-product`](../models/coinbase-exchange/get-product.md) | Validate a product id or read its tick sizes before interpreting prices and sizes. | about $0.01 per call |
| [`coinbase-exchange/get-ticker`](../models/coinbase-exchange/get-ticker.md) | Current price and 24h range of a pair; poll it instead of the order book when you only need best bid/ask. | about $0.01 per call |
| [`coinbase-exchange/get-wrapped-asset`](../models/coinbase-exchange/get-wrapped-asset.md) | The cbETH:ETH conversion rate, APY and circulating supply. | about $0.01 per call |
| [`coinbase-exchange/list-currencies`](../models/coinbase-exchange/list-currencies.md) | Find a currency id, or list every online crypto or fiat currency. | about $0.01 per call |
| [`coinbase-exchange/list-products`](../models/coinbase-exchange/list-products.md) | Find the `product_id` (e.g. | about $0.01 per call |
| [`coinbase-exchange/list-trades`](../models/coinbase-exchange/list-trades.md) | Tick-level trade history; walk `next_after` backwards for a backfill, or poll with `before` set to the newest trade id you have. | about $0.01 per call |
| [`coinbase-exchange/list-volume-summary`](../models/coinbase-exchange/list-volume-summary.md) | Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-candles", "product_id": "BASE-QUOTE"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
