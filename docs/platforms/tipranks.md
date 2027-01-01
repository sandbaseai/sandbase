# TipRanks API: 3 endpoints with pricing and code examples

Call 3 TipRanks endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tipranks/get-price-history`](../models/tipranks/get-price-history.md) | Chart or compute returns for a stock or ETF over a recent window. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tipranks%2Fget-price-history#inspect) |
| [`tipranks/get-stock`](../models/tipranks/get-stock.md) | Answer what analysts think of a stock: rating, price target, Smart Score. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tipranks%2Fget-stock#inspect) |
| [`tipranks/search-stocks`](../models/tipranks/search-stocks.md) | Resolve a company name to its TipRanks ticker before get_stock, or find a non-US listing such as GB:0LQQ. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tipranks%2Fsearch-stocks#inspect) |

## Quick start

[Preview `tipranks/get-price-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tipranks%2Fget-price-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tipranks/get-price-history", "ticker": "AAPL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
