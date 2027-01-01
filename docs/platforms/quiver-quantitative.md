# Quiver Quantitative API: 12 endpoints with pricing and code examples

Call 12 Quiver Quantitative endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`quiverquant/congress-trades`](../models/quiverquant/congress-trades.md) | Start here for 'what did Congress buy or sell recently'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fcongress-trades#inspect) |
| [`quiverquant/insider-trades-recent`](../models/quiverquant/insider-trades-recent.md) | Market-wide 'what did insiders buy or sell today'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Finsider-trades-recent#inspect) |
| [`quiverquant/institution-leaderboard`](../models/quiverquant/institution-leaderboard.md) | Find a fund's exact 13F filer name and ranking, or list top-performing institutions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Finstitution-leaderboard#inspect) |
| [`quiverquant/politician-search`](../models/quiverquant/politician-search.md) | Resolve a name like 'Pelosi' to a bioguide_id before calling politician_trades. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fpolitician-search#inspect) |
| [`quiverquant/politician-trades`](../models/quiverquant/politician-trades.md) | Everything one member traded; key is the bioguide_id from politician_search or congress_trades. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fpolitician-trades#inspect) |
| [`quiverquant/stock-analyst-targets`](../models/quiverquant/stock-analyst-targets.md) | Street expectations for a stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-analyst-targets#inspect) |
| [`quiverquant/stock-exec-compensation`](../models/quiverquant/stock-exec-compensation.md) | How much a company's executives were paid. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-exec-compensation#inspect) |
| [`quiverquant/stock-financials`](../models/quiverquant/stock-financials.md) | Fundamentals for a company; pass `statement` to get one statement only. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-financials#inspect) |
| [`quiverquant/stock-insider-trades`](../models/quiverquant/stock-insider-trades.md) | Who inside a company bought or sold its stock. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-insider-trades#inspect) |
| [`quiverquant/stock-institutional-holders`](../models/quiverquant/stock-institutional-holders.md) | Who owns a stock institutionally; fund names key into institution_leaderboard and the site's institution pages. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-institutional-holders#inspect) |
| [`quiverquant/stock-price-history`](../models/quiverquant/stock-price-history.md) | Price series for charts or return calculations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-price-history#inspect) |
| [`quiverquant/stock-quote`](../models/quiverquant/stock-quote.md) | A quick quote; for history use stock_price_history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=quiverquant%2Fstock-quote#inspect) |

## Quick start

[Preview `quiverquant/congress-trades` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=quiverquant%2Fcongress-trades) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quiverquant/congress-trades"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
