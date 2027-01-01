# US Congress API: 1 endpoints with pricing and code examples

Call 1 US Congress endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`congress/trades`](../models/congress/trades.md) | Get US Congress members' financial disclosures and stock trades (member, ticker, transaction type, amount range, and dates), filterable by… | [variable (reference: $0.00905)](https://sandbaseai.github.io/cli/?model=congress%2Ftrades#inspect) |

## Quick start

[Preview `congress/trades` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=congress%2Ftrades) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "congress/trades", "limit": 5}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
