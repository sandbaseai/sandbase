# US Treasury Daily Interest Rates API: 4 endpoints with pricing and code examples

Call 4 US Treasury Daily Interest Rates endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`home-treasury/bill-rates`](../models/home-treasury/bill-rates.md) | Pull daily U.S. Treasury bill yields, bank discount rates, and CUSIPs for 4-week to 52-week tenors by date, month, calendar year, or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=home-treasury%2Fbill-rates#inspect) |
| [`home-treasury/long-term-rates`](../models/home-treasury/long-term-rates.md) | Long-term Treasury rates or the real long-term average on a day, a month or a year. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=home-treasury%2Flong-term-rates#inspect) |
| [`home-treasury/par-yield-curve`](../models/home-treasury/par-yield-curve.md) | Pull daily U.S. Treasury par yield curve rates for 1-month to 30-year maturities from 1990 to present. Filter curves by date, month, or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=home-treasury%2Fpar-yield-curve#inspect) |
| [`home-treasury/real-yield-curve`](../models/home-treasury/real-yield-curve.md) | Get U.S. Treasury daily par real yield curve rates for 5 to 30-year maturities. Query TIPS yields by date, month, year, or Treasury URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=home-treasury%2Freal-yield-curve#inspect) |

## Quick start

[Preview `home-treasury/bill-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=home-treasury%2Fbill-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "home-treasury/bill-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
