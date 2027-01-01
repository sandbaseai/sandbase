# Coinglass API: 10 endpoints with pricing and code examples

Call 10 Coinglass endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coinglass/funding-rate-history`](../models/coinglass/funding-rate-history.md) | Historical funding rate comparison across exchanges for a coin. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Ffunding-rate-history#inspect) |
| [`coinglass/get-coin`](../models/coinglass/get-coin.md) | Detail for a symbol returned by search_coins or list_coin_markets, or pasted from a coinglass.com/currencies/<symbol> URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fget-coin#inspect) |
| [`coinglass/get-exchange`](../models/coinglass/get-exchange.md) | Detail for an exchange name from list_exchanges or a coinglass.com/exchanges/<name> URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fget-exchange#inspect) |
| [`coinglass/liquidation-history`](../models/coinglass/liquidation-history.md) | Liquidation totals over time; the issue's 'historical liquidations' example. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fliquidation-history#inspect) |
| [`coinglass/liquidation-orders`](../models/coinglass/liquidation-orders.md) | Recent large liquidations for a coin or exchange. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fliquidation-orders#inspect) |
| [`coinglass/list-coin-markets`](../models/coinglass/list-coin-markets.md) | Rank or screen coins by any market metric, or page through the whole universe. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Flist-coin-markets#inspect) |
| [`coinglass/list-exchanges`](../models/coinglass/list-exchanges.md) | Discover exchange names for other functions or compare exchanges. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Flist-exchanges#inspect) |
| [`coinglass/open-interest-history`](../models/coinglass/open-interest-history.md) | Historical open interest by exchange for a coin. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fopen-interest-history#inspect) |
| [`coinglass/price-kline`](../models/coinglass/price-kline.md) | Recent price history for a coin at m5..d1 resolution. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fprice-kline#inspect) |
| [`coinglass/search-coins`](../models/coinglass/search-coins.md) | Resolve a coin name or ticker to the `symbol` the other functions take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=coinglass%2Fsearch-coins#inspect) |

## Quick start

[Preview `coinglass/funding-rate-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coinglass%2Ffunding-rate-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinglass/funding-rate-history", "symbol": "BTC"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
