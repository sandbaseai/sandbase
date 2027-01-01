# Coinbase Exchange API: 10 endpoints with pricing and code examples

Call 10 Coinbase Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coinbase-exchange/get-candles`](../models/coinbase-exchange/get-candles.md) | Get historical OHLCV candlestick data for a Coinbase Exchange trading pair by product ID, filtered by time range boundaries and granularity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-candles#inspect) |
| [`coinbase-exchange/get-currency`](../models/coinbase-exchange/get-currency.md) | Networks and precision of an asset before interpreting sizes or addresses. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-currency#inspect) |
| [`coinbase-exchange/get-order-book`](../models/coinbase-exchange/get-order-book.md) | Liquidity and spread at a point in time; use `depth` to bound the payload. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-order-book#inspect) |
| [`coinbase-exchange/get-product`](../models/coinbase-exchange/get-product.md) | Validate a product id or read its tick sizes before interpreting prices and sizes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-product#inspect) |
| [`coinbase-exchange/get-ticker`](../models/coinbase-exchange/get-ticker.md) | Current price and 24h range of a pair; poll it instead of the order book when you only need best bid/ask. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-ticker#inspect) |
| [`coinbase-exchange/get-wrapped-asset`](../models/coinbase-exchange/get-wrapped-asset.md) | The cbETH:ETH conversion rate, APY and circulating supply. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Fget-wrapped-asset#inspect) |
| [`coinbase-exchange/list-currencies`](../models/coinbase-exchange/list-currencies.md) | Find a currency id, or list every online crypto or fiat currency. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Flist-currencies#inspect) |
| [`coinbase-exchange/list-products`](../models/coinbase-exchange/list-products.md) | List trading pairs, order book rules, and trading statuses on Coinbase Exchange. Filter products by base currency, quote currency, query,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Flist-products#inspect) |
| [`coinbase-exchange/list-trades`](../models/coinbase-exchange/list-trades.md) | Tick-level trade history; walk `next_after` backwards for a backfill, or poll with `before` set to the newest trade id you have. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Flist-trades#inspect) |
| [`coinbase-exchange/list-volume-summary`](../models/coinbase-exchange/list-volume-summary.md) | Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinbase-exchange%2Flist-volume-summary#inspect) |

## Quick start

[Preview `coinbase-exchange/get-candles` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coinbase-exchange%2Fget-candles) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-candles", "product_id": "BTC-USD"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
