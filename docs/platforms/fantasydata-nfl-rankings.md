# FantasyData NFL rankings API: 1 endpoints with pricing and code examples

Call 1 FantasyData NFL rankings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fantasydata/rankings`](../models/fantasydata/rankings.md) | This week's start/sit order or projected points for a position from FantasyData, for example half-PPR running backs or the kicker ranking. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasydata%2Frankings#inspect) |

## Quick start

[Preview `fantasydata/rankings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fantasydata%2Frankings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fantasydata/rankings", "position": "ALL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
