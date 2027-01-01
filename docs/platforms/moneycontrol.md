# Moneycontrol API: 4 endpoints with pricing and code examples

Call 4 Moneycontrol endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`moneycontrol/get-mutual-fund`](../models/moneycontrol/get-mutual-fund.md) | NAV, returns, costs and portfolio of one mutual fund scheme. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=moneycontrol%2Fget-mutual-fund#inspect) |
| [`moneycontrol/get-stock-financials`](../models/moneycontrol/get-stock-financials.md) | Revenue, profit, assets, cash flow or financial ratios over several years. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=moneycontrol%2Fget-stock-financials#inspect) |
| [`moneycontrol/get-stock-quote`](../models/moneycontrol/get-stock-quote.md) | Current price and valuation snapshot of one Indian stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=moneycontrol%2Fget-stock-quote#inspect) |
| [`moneycontrol/search`](../models/moneycontrol/search.md) | First step: resolve a company or fund name to its Moneycontrol id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=moneycontrol%2Fsearch#inspect) |

## Quick start

[Preview `moneycontrol/get-mutual-fund` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=moneycontrol%2Fget-mutual-fund) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moneycontrol/get-mutual-fund", "isin": "INF879O01027"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
