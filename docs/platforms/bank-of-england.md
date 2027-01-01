# Bank of England API: 2 endpoints with pricing and code examples

Call 2 Bank of England endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bankofengland-co-uk/get-bank-rate`](../models/bankofengland-co-uk/get-bank-rate.md) | Looking up the UK central bank base interest rate over a historical or recent date window. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bankofengland-co-uk%2Fget-bank-rate#inspect) |
| [`bankofengland-co-uk/get-series`](../models/bankofengland-co-uk/get-series.md) | Retrieving UK central bank policy rates, exchange rates, money market rates, or gilt yields by BoE series code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bankofengland-co-uk%2Fget-series#inspect) |

## Quick start

[Preview `bankofengland-co-uk/get-bank-rate` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bankofengland-co-uk%2Fget-bank-rate) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bankofengland-co-uk/get-bank-rate", "date_from": "2026-01-01", "date_to": "2026-01-15"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
