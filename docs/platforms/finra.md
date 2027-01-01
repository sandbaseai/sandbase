# FINRA API: 10 endpoints with pricing and code examples

Call 10 FINRA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`finra/ats-weekly-volume`](../models/finra/ats-weekly-volume.md) | Which dark pools (ATS) or wholesalers (non_ats) traded a ticker most, or which stocks one ATS traded most. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fats-weekly-volume#inspect) |
| [`finra/bond-detail`](../models/finra/bond-detail.md) | The CUSIP-matched quote: identity, coupon, maturity, ratings, callability and the last sale price/yield. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbond-detail#inspect) |
| [`finra/bond-price-history`](../models/finra/bond-price-history.md) | A dated quote series for a CUSIP or symbol: 'what did this bond trade at on each day in a range'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbond-price-history#inspect) |
| [`finra/bond-search`](../models/finra/bond-search.md) | Start here when you only have a ticker-like symbol prefix (AAPL) or a partial CUSIP; then call bond_detail with a returned cusip or symbol. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbond-search#inspect) |
| [`finra/bond-trades`](../models/finra/bond-trades.md) | Trade-level history for a symbol or CUSIP. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbond-trades#inspect) |
| [`finra/brokercheck-detail`](../models/finra/brokercheck-detail.md) | One known CRD number or a brokercheck.finra.org summary URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbrokercheck-detail#inspect) |
| [`finra/brokercheck-search`](../models/finra/brokercheck-search.md) | Find a firm's or broker's CRD number first; then call brokercheck_detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fbrokercheck-search#inspect) |
| [`finra/most-active-bonds`](../models/finra/most-active-bonds.md) | Market overview for a day rather than one bond. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fmost-active-bonds#inspect) |
| [`finra/short-interest`](../models/finra/short-interest.md) | How many shares of a ticker are sold short and how that moved over time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fshort-interest#inspect) |
| [`finra/short-volume-daily`](../models/finra/short-volume-daily.md) | Get FINRA Reg SHO daily short sale volumes, ratios, and facility breakdowns for any equity symbol with optional date range filters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finra%2Fshort-volume-daily#inspect) |

## Quick start

[Preview `finra/ats-weekly-volume` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=finra%2Fats-weekly-volume) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "finra/ats-weekly-volume", "symbol": "AAPL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
